"""Build only from a clean, tracked snapshot. Never reuse a release directory."""
import hashlib
import json
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZipFile

from PyInstaller.archive.readers import CArchiveReader
from version import APP_VERSION


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def git(*args):
    return subprocess.check_output(['git', *args]).decode('utf8').strip()


def main():
    if sys.version_info[:3] != (3, 14, 11) or platform.machine() != 'AMD64':
        sys.exit('Expected 3.14.11 AMD64')
    if git('status', '--porcelain'):
        sys.exit('Review and commit changes before building')
    commit = git('rev-parse', 'HEAD')
    start = datetime.now(timezone.utc)
    root = Path('build', APP_VERSION + '-' + start.strftime('%Y%m%dT%H%M%SZ')).resolve()
    root.mkdir(parents=True)
    print('Candidate only:', root, flush=True)
    files = {}
    for name in git('ls-files', '-z').split(chr(0)):
        if not name:
            continue
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(name, path)
        files[name] = digest(path)

    def run(*args, **kw):
        return subprocess.run([sys.executable, '-B', *args], cwd=root, check=True, **kw)

    run('scripts/verify_lock.py')
    run('-m', 'pip', 'check')
    run('-m', 'unittest', 'discover', '-s', 'tests', '-v')
    audit = root / 'audit.json'
    run('-m', 'pip_audit', '--strict', '-f', 'json', '-o', str(audit))

    run('-m', 'scripts.build_version')
    run('-m', 'PyInstaller', '--log-level', 'WARN', 'QiaoCapture.spec')
    run('scripts/collect_licenses.py')
    dist = root / 'dist'
    app = dist / 'QiaoCapture'
    exe = app / 'QiaoCapture.exe'
    pyz = CArchiveReader(str(exe)).open_embedded_archive('PYZ.pyz')
    blocked = ('pip', 'pip_audit', 'filelock', 'urllib3', 'PIL')
    for module in pyz.toc:
        if module in blocked or module.startswith(tuple(x + '.' for x in blocked)):
            raise ValueError(module)
    for name, dest in [('LICENSE','LICENSE.txt'), ('NOTICE.md','NOTICE.txt'),
                       ('requirements-lock.txt','requirements-lock.txt')]:
        shutil.copyfile(root / name, app / dest)
    for name in ('python314.dll','DLLs/_zstd.pyd','DLLs/pyexpat.pyd','DLLs/libcrypto-3.dll','DLLs/libssl-3.dll'):
        if digest(Path(sys.base_prefix, name)) != digest(app / '_internal' / Path(name).name):
            raise ValueError(name)
    run('scripts/package_zip.py')
    archive = dist / 'QiaoCapture-Windows-x64.zip'
    with ZipFile(archive) as z:
        contents = {n: hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist()}
        if any(digest(dist / name) != sha for name, sha in contents.items()):
            raise ValueError('ZIP content mismatch')
    manifest = dict(version=APP_VERSION, status='INTERNAL ONLY - security and license review pending',
                    commit=commit, start=start.isoformat(), end=datetime.now(timezone.utc).isoformat(),
                    python=sys.version, windows=platform.platform(), machine=platform.machine(),
                    inputs=files, exe=digest(exe), zip=digest(archive), audit=digest(audit), contents=contents)
    (dist / 'manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf8')
    print('Internal candidate only:', dist)


if __name__ == '__main__':
    main()
