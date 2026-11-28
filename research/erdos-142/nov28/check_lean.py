"""Compile the three supplied Lean modules and verify both final axiom reports."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
ALLOWED = "[propext, Classical.choice, Quot.sound]"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", default="lean")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        env = dict(os.environ)
        env["LEAN_PATH"] = folder + (os.pathsep + env["LEAN_PATH"] if env.get("LEAN_PATH") else "")
        for name in ("BridgeLogic","BridgeData","Bridge"):
            run = subprocess.run([args.lean,"-s","65536","-o",str(Path(folder)/(name+".olean")),name+".lean"],
                                 cwd=ROOT, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            print(run.stdout, end="", flush=True)
            run.check_returncode()
            if name == "Bridge":
                for theorem in ("gap_all_sizes","unpuncture"):
                    expected = f"'EightDigitsBridge.{theorem}' depends on axioms: {ALLOWED}"
                    if expected not in run.stdout.splitlines():
                        raise RuntimeError("Missing standard axiom audit for " + theorem)


if __name__ == "__main__":
    main()
