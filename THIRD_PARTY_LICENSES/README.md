# 巧截圖第三方授權與來源查核

本目錄隨 Windows 免安裝版提供。各第三方元件保留其原有授權。查核時請以實際下載的版本、檔案及隨附聲明為準。

## 清單的涵蓋範圍

`build_exe.bat` 透過 `scripts/collect_licenses.py` 收集已安裝 Python 套件的授權檔。建置工具可能列入清單，原生 DLL、插件或靜態連結元件也可能未被掃描到。

- `MANIFEST.txt` 記錄各套件找到的文件數量。請比對實際版本，留意沿用舊資料夾時殘留的其他版本。
- `MISSING_LICENSE_FILES.txt` 記錄未自動找到文件的套件。若確實隨附，須另查並補齊。若只用於建置，請在發布紀錄保存判斷依據。
- 每個實際隨附元件應記錄名稱、版本、來源定位、SHA-256、適用授權、著作權聲明及對應原始碼取得方式。無法分離的靜態庫需標明容器檔雜湊與版本證據。

## Qt 模組逐項判定

| 元件 | 查核重點 |
| --- | --- |
| QtCore、QtGui、QtWidgets、QtNetwork、PySide6、shiboken6 | 確認實際版本及採用的授權，另查平台、圖像格式和 TLS 插件 |
| [Qt Virtual Keyboard](https://doc.qt.io/qt-6/qtvirtualkeyboard-index.html) | GPLv3 或商業授權。檢查 Qt6VirtualKeyboard.dll、qtvirtualkeyboardplugin.dll 和相關 QML，不能套用其他 Qt 模組的 LGPLv3 判定 |
| [Qt PDF](https://doc.qt.io/qt-6/qtpdf-index.html) | 官方列有 LGPLv3、GPLv2 及商業授權選項。另查 PDF 內嵌第三方元件和 qpdf.dll 的相依關係 |
| OpenCV、FFmpeg 及圖像編碼庫 | 核對實際 wheel、編譯選項與內嵌庫。排除影音外掛後仍需查核 cv2.pyd 中的影像處理庫 |

僅找到 `LicenseRef-Qt-Commercial.txt` 無法證明已取得商業授權，也不能代替開源授權全文。改用 Essentials 後仍須按檔案重新查核。

## 依 LGPLv3 提供函式庫時

1. 明示程式使用的函式庫及其授權，保留必要聲明，隨附 [LGPLv3](https://opensource.org/license/lgpl-3-0) 與 [GPLv3](https://opensource.org/license/gpl-3-0) 全文。
2. 為該版實際散布的函式庫準備完整對應原始碼、修改及必要建置資料。依交付方式履行原始碼提供義務。網路下載版可在同一發布頁提供相符來源的下載與明確指引，核對版本、可用性及取得條件。一般專案首頁不足以定位該次建置的來源。
3. 保留相容函式庫的替換及執行能力，提供必要安裝資訊，不限制使用者為偵錯函式庫修改而進行逆向工程。使用 onedir 時仍需實測。

## 官方查核入口

以下連結供定位上游。發布時應另核對該版本及其適用條款。

- [Qt for Python](https://doc.qt.io/qtforpython-6/licenses.html)、[Qt LGPL 指引](https://www.qt.io/development/open-source-lgpl-obligations)、[Qt 原始碼](https://code.qt.io/cgit/qt/)
- [Python](https://docs.python.org/3/license.html)、[PyInstaller](https://pyinstaller.org/en/stable/license.html)、[OpenCV wheel 及第三方聲明](https://github.com/opencv/opencv-python/blob/4.x/LICENSE-3RD-PARTY.txt)
- [Pillow](https://github.com/python-pillow/Pillow/blob/main/LICENSE)、[NumPy](https://github.com/numpy/numpy/blob/main/LICENSE.txt)、[mss](https://github.com/BoboTiG/python-mss/blob/main/LICENSE.txt)
