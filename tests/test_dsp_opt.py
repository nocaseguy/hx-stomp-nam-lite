"""tools/dsp_opt: the patch list's shape, and with a stock .hxf (HX_STOMP_HXF) the images it builds.
The MD5s are the working repository's own builder's output for the same stock file."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
APPLY = ROOT / "tools" / "dsp_opt" / "apply.py"
PATCH = json.loads((ROOT / "tools" / "dsp_opt" / "patch.json").read_text())
BUILT = {"none": "53cb851e756f6581ec0cd9b3e5cdc76d", "b2": "cd9df566414d722b5397d9ee1e18cdf6"}


def test_patch_shape():
    groups = PATCH["groups"]
    assert len(groups) == 59 and len({g["name"] for g in groups}) == 59
    assert sum(len(g["set"]) for g in groups) == 3186
    for g in groups:
        assert len(g["stock_sha256"]) == 64 and g["first"] < g["end"] and g["set"]
        assert all(t in (3, 5, 10) for t, _, _ in g["set"])


def test_groups_do_not_overlap():
    seen = {}
    for g in PATCH["groups"]:
        for t, a, _ in g["set"]:
            assert (t, a) not in seen, (g["name"], seen.get((t, a)))
            seen[(t, a)] = g["name"]


def test_not_wired_into_the_end_user_build():
    for f in [ROOT / "build.py", *(ROOT / "web").glob("*.js"), *(ROOT / "web").glob("*.html")]:
        assert "dsp_opt" not in f.read_text(errors="ignore"), f


@pytest.mark.firmware
@pytest.mark.parametrize("heaps", BUILT)
def test_build_on_stock(tmp_path, heaps):
    stock = os.environ.get("HX_STOMP_HXF")
    if not stock:
        pytest.skip("HX_STOMP_HXF is not set")
    out = tmp_path / "out.l6ia"
    r = subprocess.run([sys.executable, str(APPLY), stock, "--heaps", heaps, "-o", str(out)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert hashlib.md5(out.read_bytes()).hexdigest() == BUILT[heaps]
