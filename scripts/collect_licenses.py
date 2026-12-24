"""Collect installed package license notices for redistribution review.

This script does not claim to satisfy all license obligations of embedded binaries.
"""
from importlib import metadata
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'dist' / 'QiaoCapture' / 'THIRD_PARTY_LICENSES'
DEST.mkdir(parents=True, exist_ok=False)
for source in (ROOT / 'THIRD_PARTY_LICENSES').iterdir():
    if source.is_file() and source.name not in ('MANIFEST.txt', 'MISSING_LICENSE_FILES.txt'):
        shutil.copy2(source, DEST / source.name)
shutil.copy2(Path(sys.base_prefix) / 'LICENSE.txt', DEST / 'CPython-LICENSE.txt')
manifest = []
missing = []
for dist in sorted(metadata.distributions(), key=lambda d: (d.metadata.get('Name') or '').lower()):
    name = dist.metadata.get('Name', 'unknown')
    version = dist.version
    files = dist.files or []
    chosen = []
    for f in files:
        filename = Path(str(f)).name.lower()
        if (filename.startswith(('license', 'licence', 'copying', 'notice', 'authors'))
                or filename.endswith('.license')) and (
                '.dist-info/' in f.as_posix() or filename == 'license-3rd-party.txt'):
            source = Path(dist.locate_file(f))
            if source.is_file():
                chosen.append(source)
    dest = DEST / f'{name}-{version}'
    if chosen:
        dest.mkdir(exist_ok=True)
        for source in chosen:
            relative = source.relative_to(dist.locate_file(''))
            target = dest / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
    elif name == 'packageurl-python' and (DEST / f'{name}-{version}-MIT.txt').is_file():
        manifest.append(f'{name}=={version}: 1 supplemental MIT license (upstream tag v{version})')
        continue
    else:
        missing.append(f'{name}=={version}')
    manifest.append(f'{name}=={version}: {len(chosen)} license/notice file(s)')
(DEST / 'MANIFEST.txt').write_text('\n'.join(manifest) + '\n', encoding='utf-8')
(DEST / 'MISSING_LICENSE_FILES.txt').write_text('\n'.join(missing) + '\n', encoding='utf-8')
print(f'Collected notices for {len(manifest)} distributions; review {len(missing)} missing-file entries.')
