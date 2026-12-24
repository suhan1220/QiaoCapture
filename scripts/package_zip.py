"""Package an existing onedir build without publishing a partial ZIP."""
import hashlib
import re
import shutil
import sys
import tempfile
import time
from pathlib import Path
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile, ZipInfo


def check_inventory(names):
    runtime = {n.lower().replace(chr(92), "/") for n in names}
    forbidden = re.compile(
        r"(?:^|/)(?:pil/|pillow[.-]|_imaging)|virtualkeyboard|qtvkb|ffmpeg|multimedia|webengine|(?:^|/)(?:avcodec|avformat|"
        r"avutil|avdevice|avfilter|swscale|swresample|postproc)(?:-\d+)?\.dll$"
    )
    unexpected = sorted(n for n in runtime if forbidden.search(n) and ("/third_party_licenses/" not in n or n.endswith((".dll", ".pyd", ".exe", ".py", ".pyc"))))
    if unexpected:
        raise ValueError(f"Unexpected runtime components: {unexpected}")
    for relative in ("cv2/cv2.pyd", "pyside6/qt6core.dll", "pyside6/qt6gui.dll",
                     "pyside6/qt6widgets.dll", "pyside6/qt6network.dll",
                     "pyside6/plugins/platforms/qwindows.dll"):
        if "qiaocapture/_internal/" + relative not in runtime:
            raise ValueError(f"Missing required runtime file: {relative}")
    if not any("/numpy/_core/_multiarray_umath." in n and n.endswith(".pyd") for n in runtime):
        raise ValueError("Missing NumPy core")


def retry_access(operation):
    for attempt in range(6):
        try:
            return operation()
        except OSError as exc:
            if attempt == 5 or not (isinstance(exc, PermissionError)
                                    or getattr(exc, "winerror", None) in (32, 33)):
                raise
            delay = min(2, 0.25 * 2 ** attempt)
            print(f"[RETRY] {exc} (waiting {delay}s)", file=sys.stderr)
            time.sleep(delay)


def package(dist):
    source = dist / "QiaoCapture"
    target = dist / "QiaoCapture-Windows-x64.zip"
    if target.exists() or (dist / "SHA256SUMS.txt").exists():
        raise FileExistsError("Use an empty candidate destination")
    for name in ("QiaoCapture.exe", "_internal/python314.dll", "LICENSE.txt",
                 "NOTICE.txt", "requirements-lock.txt", "THIRD_PARTY_LICENSES/MANIFEST.txt",
                 "THIRD_PARTY_LICENSES/LGPL-3.0-only.txt", "THIRD_PARTY_LICENSES/GPL-3.0-only.txt",
                 "THIRD_PARTY_LICENSES/CPython-LICENSE.txt", "THIRD_PARTY_LICENSES/SOURCES.md"):
        if not (source / name).is_file():
            raise FileNotFoundError(f"Missing build file: {source / name}")

    # Path.walk must surface enumeration errors instead of silently omitting files.
    def fail(error):
        raise error

    files = {}
    for folder, _, names in source.walk(on_error=fail):
        for name in names:
            path = folder / name
            files[path.relative_to(dist).as_posix()] = path.stat().st_size
    check_inventory(files)

    with tempfile.NamedTemporaryFile(dir=dist, suffix=".zip.tmp", delete=False) as tmp:
        staging = Path(tmp.name)
    try:
        with ZipFile(staging, "w", compression=ZIP_DEFLATED) as archive:
            for name in sorted(files):
                path = dist / name
                entry = ZipInfo.from_file(path, name)
                entry.compress_type = ZIP_DEFLATED
                # Open the source before starting the entry so retries cannot duplicate it.
                with retry_access(lambda: path.open("rb")) as src, archive.open(entry, "w") as dst:
                    shutil.copyfileobj(src, dst, length=1024 * 1024)

        with ZipFile(staging) as archive:
            entries = archive.infolist()
            if len(entries) != len(files) or {e.filename: e.file_size for e in entries} != files:
                raise BadZipFile("ZIP file list or sizes differ from the build directory")
            check_inventory(archive.namelist())
            bad = archive.testzip()
            if bad is not None:
                raise BadZipFile(f"CRC mismatch: {bad}")
        retry_access(lambda: staging.replace(target))
    finally:
        staging.unlink(missing_ok=True)
    with target.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    (dist / "SHA256SUMS.txt").write_text(f"{digest}  {target.name}\n", encoding="ascii")
    print(f"[OK] Verified {len(files)} files in {target}")


if __name__ == "__main__":
    try:
        package(Path(__file__).resolve().parents[1] / "dist")
    except (OSError, BadZipFile, ValueError) as exc:
        sys.exit(f"[ERROR] Could not create release ZIP: {exc}")
