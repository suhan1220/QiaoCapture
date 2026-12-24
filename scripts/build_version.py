"""Generate Windows file properties from version.py for PyInstaller."""
from pathlib import Path

from PyInstaller.utils.win32.versioninfo import (
    FixedFileInfo, StringFileInfo, StringStruct, StringTable, VarFileInfo, VarStruct, VSVersionInfo,
)

from version import APP_NAME, APP_VERSION


def version_info():
    numbers = tuple(map(int, APP_VERSION.split('.')))
    if len(numbers) == 3:
        numbers += (0,)
    if len(numbers) != 4 or any(not 0 <= n <= 65535 for n in numbers):
        raise ValueError('Expected YYYY.MM.DD or YYYY.MM.DD.revision')
    fields = {
        'FileDescription': APP_NAME,
        'FileVersion': APP_VERSION,
        'ProductName': APP_NAME,
        'ProductVersion': APP_VERSION,
        'OriginalFilename': 'QiaoCapture.exe',
    }
    return VSVersionInfo(
        ffi=FixedFileInfo(filevers=numbers, prodvers=numbers, fileType=1),
        kids=[
            StringFileInfo([StringTable('040404b0', [StringStruct(k, v) for k, v in fields.items()])]),
            VarFileInfo([VarStruct('Translation', [0x0404, 1200])]),
        ],
    )


if __name__ == '__main__':
    path = Path('build/version_info.txt')
    path.parent.mkdir(exist_ok=True)
    path.write_text(str(version_info()), encoding='utf-8')
