"""Run the release verification entry point of every project."""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    started = time.monotonic()
    projects = sorted(p for p in (ROOT / "projects").iterdir()
                      if p.is_dir() and not p.name.startswith("."))
    if not projects:
        raise SystemExit("HOLD: no projects found")
    actual = ".".join(map(str, sys.version_info[:3]))
    for project in projects:
        pin, verifier = project / ".python-version", project / "verify.py"
        if not pin.is_file() or not verifier.is_file():
            raise SystemExit(f"HOLD: {project.name} is missing its Python pin or verifier")
        expected = pin.read_text().strip()
        if sys.implementation.name != "cpython" or actual != expected:
            raise SystemExit(f"HOLD: {project.name} needs CPython {expected}; got {actual}")
        print(f"Verifying {project.name} with CPython {actual}", flush=True)
        result = subprocess.run([sys.executable, "-B", str(verifier)], cwd=project)
        if result.returncode:
            raise SystemExit(f"HOLD: {project.name} verification failed")
    print(f"PASS: {len(projects)} project(s), {time.monotonic()-started:.2f}s")


if __name__ == "__main__":
    main()
