#!/usr/bin/env python3
"""apply.py - apply the bit-exact DSP rewrites (patch.json) to an HX Stomp 3.80.0 image.

A developer tool for carrying the work into another firmware build. It is not part of the web UI
or of the end-user build. See tools/dsp_opt/README.md.

usage: python3 tools/dsp_opt/apply.py --list
       python3 tools/dsp_opt/apply.py BASE.hxf|BASE.l6ia --check [--only A,B] [--without A,B]
       python3 tools/dsp_opt/apply.py BASE.hxf|BASE.l6ia -o OUT.l6ia [--heaps none|b2] [--only A,B] [--without A,B]

Every selected group's stock range is hashed in the base first; one that differs stops the run, and
nothing is written. Units are edited in the base's own loader blocks (the last block that loads
each), so Entry 2 keeps its length; only --heaps b2 appends ZERO blocks. The result is parsed again and
must be the base's memory with exactly the intended units changed.
"""
import argparse
import hashlib
import json
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import l6ia            # noqa: E402
import patch_amp       # noqa: E402

E2_MAX = 0x80000
KNOWN = {0, 1, 2, 3, 4, 5, 10}
FORM = {3: 16, 5: 48, 2: 48, 4: 32, 1: 32, 10: 32}


def nwords(tag, cnt):
    return {5: ((cnt + 1) & ~1) * 3 // 2, 4: cnt, 3: (cnt + 1) // 2, 6: cnt * 2, 10: cnt, 9: cnt}.get(tag, 0)


def stream_blocks(e2):
    """-> (stream words, [(header index, tag, count, address)]), FINAL_INIT (tag 0) last."""
    w = list(struct.unpack("<%dI" % (len(e2) // 4), e2))
    out, i = [], 384
    while i + 3 <= len(w):
        tag, cnt, addr = w[i:i + 3]
        if tag > 12:
            raise SystemExit(f"loader stream: no block at word {i} (tag {tag:#x})")
        out.append((i, tag, cnt, addr))
        if tag == 0:
            return w, out
        i += 3 + nwords(tag, cnt)
    raise SystemExit("loader stream: FINAL_INIT not found")


def pm_parcel(a):
    base = a & ~0x1FFFF
    return 0x100000 + 2 * (base - 0x80000) + 3 * (a - base)


def unit_parcels(tag, addr):
    """The internal parcels a unit takes: (first, count); None for DDR2."""
    if tag == 3:
        return addr, 1
    if tag in (5, 2):
        return pm_parcel(addr), 3
    if tag in (4, 1, 10):
        return None if addr >= 0x200000 else (0x100000 + 2 * (addr - 0x80000), 2)
    raise SystemExit(f"loader stream: a block of tag {tag} is not understood")


def block_units(w, blk):
    i, tag, cnt, addr = blk
    if tag == 3:
        return [(addr + j, w[i + 3 + j // 2] >> (16 * (1 - (j & 1))) & 0xFFFF) for j in range(cnt)]
    if tag == 5:
        n = ((cnt + 1) & ~1) * 3 // 2
        raw = struct.pack("<%dI" % n, *w[i + 3:i + 3 + n])
        return [(addr + j, int.from_bytes(raw[6 * j:6 * j + 6], "little")) for j in range(cnt)]
    if tag in (4, 10):
        return [(addr + j, w[i + 3 + j]) for j in range(cnt)]
    if tag in (1, 2):
        return [(addr + j, 0) for j in range(cnt)]
    raise SystemExit(f"loader stream: a block of tag {tag} is not understood")


def image(e2):
    """-> (internal {parcel: (form, unit address, value, place)}, DDR2 {word: value}, owner {key: block})."""
    w, blocks = stream_blocks(e2)
    mem, ext, owner = {}, {}, {}
    for bi, blk in enumerate(blocks):
        _, tag, _, _ = blk
        if tag == 0:
            break
        if tag not in KNOWN:
            raise SystemExit(f"loader stream: tag {tag} is not understood")
        for a, v in block_units(w, blk):
            up = unit_parcels(tag, a)
            if up is None:
                ext[a] = v
                owner[("x", a)] = bi
            else:
                for k in range(up[1]):
                    mem[up[0] + k] = (FORM[tag], a, v, k)
                    owner[up[0] + k] = bi
    return mem, ext, owner


def range_hash(img, space, lo, hi):
    mem = img[0] if space == "internal" else img[1]
    rows = []
    for p in range(lo, hi):
        v = mem.get(p)
        if v is None:
            return None
        rows.append([p] + (list(v) if space == "internal" else [32, p, v, 0]))
    return hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()


def set_unit(w, blocks, owner, tag, addr, value):
    up = unit_parcels(tag, addr)
    keys = [("x", addr)] if up is None else [up[0] + k for k in range(up[1])]
    own = {owner.get(k) for k in keys}
    if len(own) != 1 or None in own:
        raise SystemExit(f"{addr:#x} (tag {tag}): not loaded by one block of the base")
    i, btag, cnt, baddr = blocks[own.pop()]
    if btag != tag or not baddr <= addr < baddr + cnt:
        raise SystemExit(f"{addr:#x} (tag {tag}): the block that loads it has tag {btag}")
    j = addr - baddr
    if tag == 3:
        k, sh = i + 3 + j // 2, 16 * (1 - (j & 1))           # the first parcel of a pair is the high half
        w[k] = w[k] & ~(0xFFFF << sh) & 0xFFFFFFFF | (value & 0xFFFF) << sh
    elif tag == 5:
        k, o = i + 3 + (6 * j) // 4, (6 * j) % 4
        raw = bytearray(struct.pack("<2I", w[k], w[k + 1]))
        raw[o:o + 6] = int(value).to_bytes(6, "little")
        w[k], w[k + 1] = struct.unpack("<2I", bytes(raw))
    elif tag in (4, 10):
        w[i + 3 + j] = value & 0xFFFFFFFF
    else:
        raise SystemExit(f"tag {tag}: no in-place edit")


def check_heaps(img, h):
    vals = []
    for k in range(11):
        v = img[0].get(0x100000 + 2 * (h["table"] + k - 0x80000))
        vals.append(v[2] if v else None)
    if vals[:5] != h["stock"] or vals[6:] != h["words"]:
        raise SystemExit(f"DM {h['table']:#x}: the base's heap table is not the stock one")
    for b, n in zip(h["b2"], h["words"]):
        taken = [a for a in range(b, b + n) if 0x100000 + 2 * (a - 0x80000) in img[0]]
        if taken:
            raise SystemExit(f"--heaps b2: the base loads {len(taken)} words of {b:#x}..{b + n:#x} (first {taken[0]:#x}); "
                             "Block 2's tail is in use (a NAM build?): use --heaps none")


def heap_zero_blocks(h):
    runs = []
    for b, n in sorted(zip(h["b2"], h["words"])):
        if runs and runs[-1][0] + runs[-1][1] == b:
            runs[-1][1] += n
        else:
            runs.append([b, n])
    return [x for b, n in runs for x in (1, n, b)]


def select(p, only, without):
    known = {g["name"] for g in p["groups"]}
    a = set(only.split(",")) if only else set(known)
    b = set(without.split(",")) if without else set()
    if (a | b) - known:
        raise SystemExit(f"unknown groups: {sorted((a | b) - known)}")
    names = a - b
    for x, y in p["together"]:
        if (x in names) != (y in names):
            raise SystemExit(f"{x} and {y} go together")
    return [g for g in p["groups"] if g["name"] in names]


def apply_patch(e2, p, groups, heaps):
    img = image(e2)
    bad = [g["name"] for g in groups if range_hash(img, g["space"], g["first"], g["end"]) != g["stock_sha256"]]
    if bad:
        raise SystemExit(f"the base differs from stock 3.80.0 in {len(bad)} group(s): {', '.join(bad)} "
                         "(leave them out with --without, or port them by hand)")
    if heaps == "b2":
        check_heaps(img, p["heaps"])
    w, blocks = stream_blocks(e2)
    want = {}
    for g in groups:
        for tag, addr, v in g["set"]:
            set_unit(w, blocks, img[2], tag, addr, v)
            want[(tag, addr)] = v
    if heaps == "b2":
        for k, v in enumerate(p["heaps"]["b2"]):
            set_unit(w, blocks, img[2], 4, p["heaps"]["table"] + k, v)
            want[(4, p["heaps"]["table"] + k)] = v
    new = struct.pack("<%dI" % len(w), *w)
    if heaps == "b2":
        new = patch_amp.inject_sharc_ldr_blocks(new, heap_zero_blocks(p["heaps"]))
    if len(new) > E2_MAX:
        raise SystemExit(f"Entry 2 would be {len(new)} bytes, over {E2_MAX}")
    read_back(e2, new, want, p["heaps"] if heaps == "b2" else None)
    return new, len(want)


def read_back(old, new, want, heaps):
    a, b = image(old), image(new)
    if struct.unpack("<384I", old[:1536]) != struct.unpack("<384I", new[:1536]):
        raise SystemExit("read back: the boot kernel changed")
    zero = set()
    if heaps:
        for base, n in zip(heaps["b2"], heaps["words"]):
            for x in range(base, base + n):
                zero.update((0x100000 + 2 * (x - 0x80000), 0x100000 + 2 * (x - 0x80000) + 1))
    allowed = set()
    for (tag, addr), v in want.items():
        up = unit_parcels(tag, addr)
        if up is None:
            if b[1].get(addr) != v:
                raise SystemExit(f"read back: DDR2 {addr:#x}")
            allowed.add(("x", addr))
        else:
            for k in range(up[1]):
                got = b[0].get(up[0] + k)
                if not got or got[2] != v:
                    raise SystemExit(f"read back: {addr:#x}")
                allowed.add(up[0] + k)
    for q in set(a[0]) | set(b[0]):
        if a[0].get(q) != b[0].get(q) and q not in allowed and q not in zero:
            raise SystemExit(f"read back: parcel {q:#x} changed and was not asked for")
    for q in set(a[1]) | set(b[1]):
        if a[1].get(q) != b[1].get(q) and ("x", q) not in allowed:
            raise SystemExit(f"read back: DDR2 {q:#x} changed and was not asked for")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("base", nargs="?")
    ap.add_argument("-o", "--out")
    ap.add_argument("--patch", default=os.path.join(HERE, "patch.json"))
    ap.add_argument("--heaps", choices=("none", "b2"), default="none",
                    help="b2: move the audio-buffer heaps to Block 2's tail (not with NAM; default none)")
    ap.add_argument("--only")
    ap.add_argument("--without")
    ap.add_argument("--check", action="store_true", help="check the base and report; write nothing")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    p = json.load(open(a.patch))
    if a.list:
        for g in p["groups"]:
            print(f"{g['name']:16} {g['engine']:11} {len(g['set']):>4} units  {g['about']}")
        return
    if not a.base or not (a.out or a.check):
        ap.error("give BASE and -o OUT (or --check)")
    data, _ = patch_amp.load_l6ia_from_any(a.base)
    e2 = l6ia.swap32(patch_amp.get_entry_swapped(data, 2))
    groups = select(p, a.only, a.without)
    new, n = apply_patch(e2, p, groups, a.heaps)
    print(f"{len(groups)} groups, {n} units; heaps {a.heaps}; Entry 2 {len(e2)} -> {len(new)} bytes; read back OK")
    if a.check:
        return
    out = l6ia.rebuild_archive(data, {2: l6ia.swap32(new)})[0]
    patch_amp.save_l6ia_to_any(out, a.out)
    print(f"{a.out}: {len(out)} bytes, MD5 {hashlib.md5(out).hexdigest()} (not run on a unit by this tool)")


if __name__ == "__main__":
    main()
