# 2026.12.24.3 內部驗證版授權待辦

本包未核准散布。MANIFEST.txt 是建置環境文件盤點，目錄內保留原始相對路徑，避免同名 LICENSE 相互覆寫。個別元件的著作權及例外以隨附全文為準。

|範圍|已收集及仍需確認|
|---|---|
|CPython 3.14.11|CPython-LICENSE.txt 及 [PSF 原始碼](https://www.python.org/downloads/release/python-31411/)。核對 OpenSSL、libffi、Expat、zstd、xz、bzip2、zlib-ng 的隨附條款及完整 NOTICE。|
|Qt、PySide6 Essentials、shiboken6 6.12.1|兩個 wheel 的 metadata 列 LGPL-3.0-only 或 GPL-2.0-only 或 GPL-3.0-only。LicenseRef-Qt-Commercial.txt 不能證明取得商業授權。擬依 LGPLv3 動態連結，見 NOTICE.txt、SOURCES.md 及隨附 GPLv3、LGPLv3。逐件核對 Core、Gui、Widgets、Network、Svg、插件及內嵌庫的 [Qt 模組條款](https://doc.qt.io/qt-6/licensing.html)，補足精確來源、修補、建置及安裝資訊，驗證可替換。若有 GPL-only 元件，另行決定相容散布方式。|
|OpenCV 4.14.0.94|保留 Apache 2.0、包裝程式與 LICENSE-3RD-PARTY。對照 [上游](https://github.com/opencv/opencv/tree/4.14.0/3rdparty) 逐一核對 zlib、JPEG、WebP、PNG、TIFF、OpenJPEG、OpenEXR、IPP/IW、ITT、protobuf、flatbuffers 及必要 NOTICE。外掛聲明不代表已包含該 DLL。|
|NumPy 2.5.5、mss 10.2.0|保留 wheel 所附 BSD、MIT 等聲明，另核 OpenBLAS、編譯器執行庫和各自內嵌相依。|
|PyInstaller 6.22.3|保留 COPYING.txt。核對 [GPL 啟動器例外](https://pyinstaller.org/en/stable/license.html) 及掛鉤的適用範圍，確認使用未修改的上游啟動器。|
|Microsoft Runtime|逐檔核對 VCRUNTIME、MSVCP 等來源、版本與 [Microsoft 可散布清單和權利](https://learn.microsoft.com/en-us/cpp/windows/redistributing-visual-cpp-files)。隨 wheel 提供不能單獨證明再散布權。|
|稽核及建置|pip、pip-audit、requests、CacheControl、filelock、urllib3 等文件供追溯。是否散布程式碼應依成品資料夾及 PYZ 判定。|

其他圖示權利、未辨識靜態內容、開源與商業條款均待發布者逐項確認。
