"""Rebuild the positive-density proof and the A/B good-endpoint theorems.

Run from a checkout with Python 3 and the repository's Lean toolchain:

    lake exe cache get
    python3 scripts/check_good_starts.py

The dependency is a single source file importing Mathlib. Its pinned digest
matches Conjectures.Goldbach.CentralPositiveDensity in the public index at
https://www.goldbach.tech/verified-imports.json.
"""

import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parents[1]
REVISION = "d1e721109f4ec2055b22fedb90cbcea983bc3849"
MODULE = Path("Conjectures/Goldbach/CentralPositiveDensity.lean")
URL = (
    "https://raw.githubusercontent.com/CGandGameEngineLearner/goldbach-proofs/"
    f"{REVISION}/lean/{MODULE.as_posix()}"
)
SHA256 = "e9c377dc168ac98f614a34d9efbf3a12f9632d1cbe613a5a3be9eeade3a756bf"


def main():
    with urlopen(URL, timeout=60) as response:
        source = response.read()
    if hashlib.sha256(source).hexdigest() != SHA256:
        raise SystemExit(f"Source hash mismatch for {URL}")

    # Ask Lake for the executable search path and the module path together,
    # including platform-specific entries for any shared libraries.
    with tempfile.TemporaryDirectory(prefix="goldbach-good-starts-") as directory:
        build = Path(directory).resolve()
        dependency = build / MODULE
        dependency.parent.mkdir(parents=True)
        dependency.write_bytes(source)
        subprocess.run(
            ["lake", "env", sys.executable, __file__, "--compile", str(build)],
            cwd=ROOT,
            check=True,
        )


def compile_proof(build):
    dependency = build / MODULE
    environment = os.environ.copy()
    environment["LEAN_PATH"] = os.pathsep.join([str(build), environment["LEAN_PATH"]])
    subprocess.run(
        ["lean", "-R", str(build), "-o", str(dependency.with_suffix(".olean")), str(dependency)],
        cwd=ROOT,
        env=environment,
        check=True,
    )
    subprocess.run(
        ["lean", "examples/TwoShiftGoodStarts.lean"],
        cwd=ROOT,
        env=environment,
        check=True,
    )


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--compile":
        compile_proof(Path(sys.argv[2]))
    else:
        main()
