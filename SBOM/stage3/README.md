# 巧截圖 2026.12.24.1 內部候選版

**暫停正式發布。** 2026/12/24 查核至 12/23 之監控項目。[第一輪 CVE、GHSA 及 PyPI 回應](monitor.csv) 和 [替代來源查詢](retry.csv) 保存原始狀態。PyPI latest 是查詢當時可見的版本。API 404 的後續人工複核見下文，以各專案公告為準。未驗證的歷史修補、分數及停維推論不沿用。

## 建置基準

|識別|驗證值|
|---|---|
|候選建置提交|c250da1a5b61088fe10cfb613a38febca7a24e52|
|Windows 11 x64 26200，臺北時間|2026/12/24 10:17:03 至 10:19:28|
|輸出|build/2026.12.24.1-20261224T021703Z/dist/|
|ZIP SHA-256|561793482e06e654762d97ebedccc91d451bb7b15d1593b0a40bfa176ec289cb|
|EXE SHA-256|8e6171179fe13a5553084452d811e703b53dd30793c6819a234ced0273f4f661|
|main.py SHA-256|17ccf67d1c8804dc1702b50182ffab084d271340e2400cbd8964982c8848e453|
|requirements-lock.txt SHA-256|5a588543be7c609fabef0099df2346b66bf69e0689af371d0a72b3e98e2d8ebf|

[輸入與 ZIP 逐檔雜湊](manifest.json)／[建置環境套件](python.csv)／[pip-audit](audit.json)／[PE 版本及一般與延遲匯入](native.csv)／[內嵌庫](embedded.csv)／[啟動模組取樣](modules.txt)。內嵌表依前版容器相同雜湊沿用證據，改版容器另核，未完整涵蓋靜態相依。

### 驗收結果

1. 40 筆鎖定比對及 pip check 通過。12 項測試通過，含框選、取消、重疊與末段拼接、預覽、PNG 像素回讀及更新行為。security_check.bat 如實回報下列 Pillow 問題，退出碼 1。
2. 以 build_exe.bat 實建。379 檔 ZIP CRC、原目錄與獨立解壓內容 SHA-256 一致。12/18 精簡版與本版 EXE 的 main 程式碼物件遞迴比對位元碼、名稱及常數均符合現行 main.py。PYZ 未見稽核套件、requests、CacheControl 或 ImageMath。python314.dll、OpenSSL 兩個 DLL、pyexpat.pyd、_zstd.pyd 均與新環境同檔。SQLite 在環境內，成品未見 SQLite DLL。
3. 130 個原生檔案未見 FFmpeg 主要匯入。Analysis 過濾後、COLLECT、資料夾及 ZIP 檢查通過。第一次從解壓目錄啟動 Access is denied，確認 EXE 雜湊後以一般工作目錄重試，看到巧截圖 v2026.12.24.1 手動模式、Qt6、qwindows、python314、cv2，模組取樣未見 FFmpeg。CloseMainWindow 與 8 秒等待均回傳 false，之後查詢未見程序，正常退出碼未確認。
4. 40 筆授權收集紀錄，缺檔表空白。另見 [核對表](../../THIRD_PARTY_LICENSES/REVIEW.md)。MSVCP、VCRUNTIME 於根執行庫、PySide6、shiboken6、NumPy 目錄共 11 件。逐檔再散布權、Qt 精確對應來源與重建資料、替換測試、圖示及原生第三方條款仍待確認。未取得商業授權證據。
5. 未完成無 Python 的 Windows 10／11 首次啟動與退出、實體多螢幕及不同 DPI、完整 EXE 操作、全程網路及模組追蹤。未簽章、未上傳。12/18 使用者測試不移用至此版。

收到資料時沒有 .git 或 AGENTS.md。新建本機基準 db6e44913ce74e56778b18a67e8f08203f6fe615，沒有舊版提交證據。12/18 的兩份清單分屬不同封裝。478d3b64… 版僅有歷史記錄，當時未見 Esc 熱鍵方法。現有 dist 是 [92b4ba32… 精簡版](../v2026.12.18-92b4ba327425/README.md)，EXE 已見 register_escape、nativeEvent。舊包沒有套用本次 Runtime 更新。main.py、updates.py 不改，更新來源停用。

使用 [PSF Windows x64 正式版](https://www.python.org/downloads/release/python-31411/) 3.14.11，驗證 Authenticode。安裝程式 SHA-256 為 6151191bc5710e215e92edd214056313415330105e563c8028b78054539dabae。為保留 3.14.10，使用同版 PSF 簽署之 amd64/core、exe、lib、dev MSI 行政解壓至 build/psf3114/runtime。pip.msi 行政解壓回傳 1603，改用 lib 已附 ensurepip 26.3 建立 .venv314-rc，依鎖定檔安裝 wheel。保留此 runtime 供環境使用。其他主機可安裝同版官方 Python 再執行 build_exe.bat。run.bat 仍指向舊開發環境。

唯一候選入口 build_exe.bat 使用乾淨 Git 工作樹、獨立時間目錄和 QiaoCapture.spec。執行 scripts/security_check.bat 或 Actions 時完整呈報漏洞。候選建置僅容許下列單筆 Pillow 結果進入內部測試，任何其他掃描發現須重新審查。版本鎖未固定 wheel 雜湊，封裝含時間資訊，尚未驗證位元完全一致重建。

## 安全判定

- [CPython Windows 組態](https://github.com/python/cpython/blob/v3.14.11/PCbuild/python.props) 與本機 API 顯示 OpenSSL 3.5.10、Expat 2.11.0、zstd 1.6.0、SQLite 3.50.4、zlib 相容版本 1.3.1.zlib-ng。組態另列 zlib-ng 2.2.5、XZ 5.2.5、bzip2 1.0.8、libffi 3.4.4，屬建置推定。依 CVE 紀錄，3.14.11 已涵蓋 119170、103995，zstd 已超過 124851 範圍，Expat 超過 124317、128241 範圍，後者涉及 xmlwf。[CVE-2026-147483](https://www.cve.org/CVERecord?id=CVE-2026-147483) 的衝突 Content-Length 問題仍影響 3.14.11，3.14.12 門檻尚未見正式安裝檔。維持停用更新，網路工具仍需追蹤。
- [urllib3 2.8.1 公告](https://github.com/urllib3/urllib3/releases/tag/2.8.1) 確認 CVE-2026-141412 至 141415 依序涉及代理、gzip、負數分塊、Brotli。獨立 2.8.1 已達門檻，未裝 brotlicffi。pip 26.3.1 仍內建 2.8.0，網路安裝風險未結案，維持 TLS 驗證，等待官方更新。requests 2.34.2 已超過 25645 的 2.33.0 門檻。
- 歷史 filelock.csv 的 30 筆逐項查詢見 monitor.csv。另核 [Unix 鎖 4.3.3](https://github.com/tox-dev/filelock/security/advisories/GHSA-fc9f-wpf7-548x)、[SoftReadWriteLock 4.4.2](https://github.com/tox-dev/filelock/security/advisories/GHSA-wr33-425q-xc9r) 與 Windows 非同步鎖 4.2.12。維持 4.6.2，CacheControl 0.14.4 預設使用 FileLock。[4.7.0](https://github.com/tox-dev/filelock/releases/tag/4.7.0) 新增 Windows mode=0o600 軟鎖檔權限限制，未見此路徑使用 SoftFileLock 或 StrictSoftFileLock。
- [Pillow CVE-2026-137940](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9) 尚無公布修補版。未使用 ImageMath 有號整數除法與取餘數，排除其 Python 和原生模組。13.0.0 已達 GHSA-78g4-xqwv-q3g8 門檻。OpenCV 4.14.0.94 仍含 libpng 1.6.57，低於 [1.6.59](https://github.com/pnggroup/libpng/security/advisories/GHSA-qvg3-h654-xq3j)，OpenJPEG 2.5.3 的 [OSV-2025-219](https://osv.dev/vulnerability/OSV-2025-219) 回補未證實。輸入為螢幕像素，未用外部檔案解碼。維持 4.x。
- Essentials 與 shiboken6 6.12.1，直接使用 Core、Gui、Widgets，保留 Network、Svg 及平台插件。Qt 116337、82292 已達 6.12.1、6.11.3 門檻。[PyInstaller](https://github.com/pyinstaller/pyinstaller/security/advisories/GHSA-9fxf-4qw3-ghmr) 6.22.3 超過 6.22.1 門檻。
- FFmpeg 7.1 分支依 CNA 紀錄，154751、154753、154765 修於 7.1.4，154763、154764 修於 7.1.6。73681 列低於 8.1.3，未證實 7.x 回補。156404 涉及 32 位 SITI，156405、156415 涉及 afir、paletteuse，公告範圍含 9.1。詳見逐案來源欄。開發 wheel 仍帶外掛。排除指定 DLL 可減少暴露，無法由檔名或一次執行證明所有靜態副本與外部載入皆不存在，九案未宣告完全不適用或上游全數修補。
