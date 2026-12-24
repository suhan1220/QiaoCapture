# -*- mode: python ; coding: utf-8 -*-
from pathlib import PureWindowsPath
from scripts.package_zip import check_inventory

def verify_toc(entries):
    check_inventory(['QiaoCapture/_internal/' + name.replace(chr(92), '/') for name, _, _ in entries])



a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[('assets/app.ico', 'assets')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["pip", "pip_audit", "filelock", "urllib3", "PIL"] + ['PySide6.' + name for name in (
        'QtMultimedia', 'QtMultimediaWidgets', 'QtWebEngineCore',
        'QtWebEngineWidgets', 'QtWebEngineQuick', 'QtPdf', 'QtPdfWidgets',
    )],
    noarchive=False,
    optimize=0,
)
# The cv2 hook bundles this backend even for the headless Windows wheel.
# Require a new review if the pinned wheel changes its layout.
video = PureWindowsPath('cv2/opencv_videoio_ffmpeg4140_64.dll')
matches = [item for item in a.binaries if PureWindowsPath(item[0]) == video]
if (len(matches) != 1 or matches[0][2] != 'BINARY'
        or PureWindowsPath(matches[0][1]).name.lower() != video.name):
    raise RuntimeError('Review OpenCV video plugin inventory')
a.binaries.remove(matches[0])
unused = {
    PureWindowsPath('PySide6/plugins/platforminputcontexts/qtvirtualkeyboardplugin.dll'),
    PureWindowsPath('PySide6/plugins/imageformats/qpdf.dll'),
}
a.binaries = [entry for entry in a.binaries if PureWindowsPath(entry[0]) not in unused]
if not any(PureWindowsPath(item[0]) == PureWindowsPath('cv2/cv2.pyd') for item in a.binaries):
    raise RuntimeError('Missing OpenCV image processing module')
verify_toc(a.binaries + a.datas)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='QiaoCapture',
    version='build/version_info.txt',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['assets/app.ico'],
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name='QiaoCapture',
)

verify_toc(coll.toc)
