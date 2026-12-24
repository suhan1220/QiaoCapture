# 巧截圖候選版的 Qt 函式庫來源

此版使用 PySide6-Essentials 6.12.1 與 shiboken6 6.12.1 的 Windows x64 wheel。Qt 函式庫採動態載入，相關授權全文見本目錄的 LGPL-3.0-only.txt 和 GPL-3.0-only.txt。

- [Qt 6.12.1 上游原始碼](https://download.qt.io/official_releases/qt/6.12/6.12.1/single/qt-everywhere-src-6.12.1.tar.xz)
- [Qt for Python 及 shiboken6 6.12.1 上游原始碼](https://download.qt.io/official_releases/QtForPython/pyside6/PySide6-6.12.1-src/pyside-setup-everywhere-src-6.12.1.tar.xz)
- [Qt for Python 建置說明](https://doc.qt.io/qtforpython-6/building_from_source/index.html)

可在副本中關閉程式後替換 `_internal/PySide6/` 下的 Qt DLL 與配套插件，保持 Windows x64 架構、介面及相對目錄相容，再啟動程式測試。使用者可為偵錯函式庫修改而進行逆向工程。

本表提供上游來源。正式散布前，發布者仍需核對實際 wheel 所用的修補、對應原始碼、必要建置資料及來源取得方式，並隨發布版補齊。

## 補充授權檔案

- [LGPL-3.0-only.txt](https://github.com/qt/qtbase/blob/v6.12.1/LICENSES/LGPL-3.0-only.txt) 及 [GPL-3.0-only.txt](https://github.com/qt/qtbase/blob/v6.12.1/LICENSES/GPL-3.0-only.txt) 取自 QtBase v6.12.1。
- [packageurl-python 0.17.6 MIT 聲明](https://github.com/package-url/packageurl-python/blob/v0.17.6/mit.LICENSE) 補充建置工具套件未隨 wheel 提供的授權文件。
