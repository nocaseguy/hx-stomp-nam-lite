# Bit-exact DSP rewrites: patch list for developers

This is an optional patch for people who maintain their own HX Stomp firmware build. It makes the stock effects use fewer DSP cycles without changing their arithmetic.

It is **not** part of `build.py`, the web UI or the release firmware. Nothing here runs unless you call it.

- `patch.json`: 59 groups (one rewritten routine each), 3,186 changed units
- `apply.py`: checks a base image and applies the list
- Research and measurements: [docs/research/dsp_opt/](../../docs/research/dsp_opt/README.md)

## What is in the patch list

For each group: the address range of the stock routine, a SHA-256 of the stock code there, and the new value of each unit the rewrite changes. Unchanged stock instructions are not in the file, and no stock listing or disassembly is. The rest comes from the `.hxf` you supply.

Only Entry 2 (the SHARC program) changes. Entry 2 of HX Stomp 3.80.0 and HX Stomp XL 3.80.0 is byte-identical, so the list applies to both.

## Use

```sh
python3 tools/dsp_opt/apply.py --list                            # the groups
python3 tools/dsp_opt/apply.py YOUR.hxf --check                  # does it apply? writes nothing
python3 tools/dsp_opt/apply.py YOUR.hxf -o out.l6ia              # rewrites only
python3 tools/dsp_opt/apply.py STOCK.hxf --heaps b2 -o out.l6ia  # rewrites + buffer move
python3 tools/dsp_opt/apply.py YOUR.hxf --without rev_445,fb_win -o out.l6ia
tools/hx_ramrun.sh out.l6ia STOCK.hxf                            # try it from RAM
```

Apply it **after** your own patches. Units are edited inside the base's existing loader blocks, so Entry 2 keeps its length, which matters on images close to the 512 KiB partition limit. If your build changed a routine in the list, the hash check stops the run and names the group. Leave that group out with `--without`, or port it by hand. `binscan` + `binscan_x2` and `nonlin_taps_a` + `nonlin_taps_b` must be applied or left out as pairs.

### The buffer move (`--heaps b2`)

This moves the five audio-buffer heaps out of Block 0, where the kernels run, to `0xc7b3e..0xc7fee` at the end of Block 2. On the unit it made every preset about 1.5 points of DSP lighter.

It is off by default because that memory must be free. **NAM A2 Lite uses it**, so a NAM build must stay at `--heaps none`, and the tool refuses otherwise. A build that needs both has to find its own room for the heaps. Each heap must keep its stock base address modulo 16.

## How far this has been proven

| Claim | Status |
|---|---|
| Each rewrite gives the same memory and registers as the stock routine | Run against stock on the ADSP-21469 itself, on generated inputs, one routine at a time |
| Load savings | Measured on an HX Stomp, from RAM, on stock + rewrites + buffer move + test blocks |
| `apply.py` output | Byte-identical to the working repo's builder on stock (both heap modes) and on a NAM A2 Lite image |
| **The exact images this tool writes** | **Not run on a unit** |
| **NAM A2 Lite + this patch** | **Built only, never run** |
| **HX Stomp XL, HX Effects** | **Never run.** HX Effects has not been checked at all |
| Long soak, full-preset dropout test | Not done |

Limits on the proof:

- The on-chip comparison tests each routine alone on a bench, not inside the running firmware. A recording cannot settle bit-exactness, because the USB recording chain itself differs by one step in the last bit from take to take.
- Two rewrites rely on the worker thread running with 32-bit rounding. That comes from reading the thread set-up code and was not observed on the running unit.
- One status flag (SV) can differ on exit from the bin scan. Nothing reads it on any path.
- The comparison harness needs the stock listing, so it stays in the working repository. `--check` confirms your base matches what was proven, but it does not repeat the proof.

## `dsp_cost` is not changed

The firmware admits blocks by a fixed cost per model, and this patch leaves those numbers alone, so **it does not let a preset hold an extra block by itself**. Measured worst cases and the costs they imply are in [DSP_COST_OPT.md](../../docs/research/dsp_opt/DSP_COST_OPT.md). Before you lower any cost, play the worst block combinations it would admit on a unit: those have not been tested.
