"""Check the complete build environment against the reviewed Windows lock."""
from importlib.metadata import distributions
from pathlib import Path
import re
import sys


def canonical(name):
    return re.sub(r"[-_.]+", "-", name).lower()


def read_lock(path):
    pins = {}
    for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = line.partition("#")[0].strip()
        if not line:
            continue
        match = re.fullmatch(r"([\w.-]+)==([\w.+!-]+)", line)
        if not match or canonical(match[1]) in pins:
            raise ValueError(f"{path.name}:{number}: expected one unique name==version pin")
        pins[canonical(match[1])] = match[2]
    if not pins:
        raise ValueError(f"{path.name} contains no pins")
    return pins


def main():
    try:
        pins = read_lock(Path(__file__).resolve().parents[1] / "requirements-lock.txt")
    except (OSError, ValueError) as exc:
        sys.exit(f"[ERROR] {exc}")
    actual = {canonical(d.name): d.version for d in distributions()}
    if actual != pins:
        for name in sorted(actual.keys() | pins.keys()):
            if actual.get(name) != pins.get(name):
                print(f"[ERROR] {name}: locked={pins.get(name, 'absent')} "
                      f"installed={actual.get(name, 'absent')}")
        sys.exit("[ERROR] Review dependencies or use a clean .venv314-rc2. Lock unchanged.")
    print(f"[OK] All {len(pins)} package versions match requirements-lock.txt.")


if __name__ == "__main__":
    main()
