# 巧截圖 v2026.12.24.3 內部候選版

**暫未核准公開。** 本紀錄適用於 2026-12-24 05:41:36 UTC 開始的建置。相同版號重新打包後，請先比對完整 [ZIP 校驗值](SHA256SUMS.txt)。

| 項目 | 本次建置 |
| --- | --- |
| Git 提交 | `58ff08288d98b6fca56199ee02b75550e939e905` |
| 成品目錄 | `build/2026.12.24.3-20261224T054136Z/dist/` |
| 建置環境 | Windows 11 x64、CPython 3.14.11、PyInstaller 6.22.3 |
| QiaoCapture-Windows-x64.zip | 81,414,145 bytes，共 372 個檔案 |
| ZIP SHA-256 | `132e45c8cee69d59b5d1924299cdf3f4b95582238ed000cf2ce6d97656d2c734` |
| EXE SHA-256 | `4ed40783fa834a8234b27f1843eb4dddcb1a18bca2bcf99998e8a03b0f16b69c` |
| EXE 數位簽章 | 未簽章 |

## 已完成的查核

- [建置清單](manifest.json) 的 72 個輸入檔案對應上表提交。後續補入的驗收文件不屬於該次建置輸入。已核對 ZIP、EXE、稽核報告與 ZIP 內逐檔雜湊。
- [建置環境](python.csv) 的 39 個套件符合鎖定版本，包含建置及稽核工具。`pip check` 通過，[嚴格稽核](audit.json) 在當次查詢未列出已知漏洞。
- 15 項原始碼測試通過，涵蓋框選、拼接、PNG 儲存及更新查詢。更新來源為 `suhan1220/QiaoCapture`，自動檢查預設關閉。測試使用模擬回應。
- [原生檔案](native.csv) 列出 124 個 EXE、DLL 或 PYD 及匯入資訊。[內嵌庫](embedded.csv) 的 17 筆資料沿用[前版](../rc2/README.md)相同宿主檔案雜湊的證據，XZ 與 bzip2 版本待查，libwebp 僅有解碼器 ABI，OpenBLAS 版本為初步判讀。OpenCV FFmpeg 外掛出現在 Analysis，最終 COLLECT 和 ZIP 均已排除。PYZ 未見 PIL、pip、pip_audit、urllib3 或 filelock。
- 在已安裝 Python 的 Windows 11 主機解壓至中文路徑，以隱藏模式啟動。視窗標題和 EXE 版本均為 2026.12.24.3，送出 WM_CLOSE 後退出碼為 0。[執行期紀錄](runtime.txt) 僅列出當時載入的 35 個隨附模組，依 Windows 路徑忽略大小寫比對，均可在 ZIP 中找到。

## 公開前待辦

依[發布檢查清單](../../RELEASE_CHECKLIST.md)完成無 Python 主機的可見介面操作、實體 Esc、多螢幕、DPI、拼接與 PNG 回讀，並驗證預設離線、斷網、手動及自動更新流量。依[資安更新報告](../../SECURITY_UPDATE_REPORT.md)和[授權核對表](../../THIRD_PARTY_LICENSES/REVIEW.md)繼續複核原生與內嵌元件、圖示、Qt 對應來源與替換方式及第三方散布權。授權收集工具未列出缺檔，散布審查仍未完成。
