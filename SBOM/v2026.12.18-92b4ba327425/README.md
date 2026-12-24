# 巧截圖 v2026.12.18 精簡版 SBOM 與驗收紀錄

**候選包已建置，使用者回報整體實測通過，暫緩公開發布。** 2026/12/18 的建置驗證環境為 Windows 11 x64（26200）。使用者實測環境未提供。工作區沒有 Git 提交編號，以下列雜湊區別同版本號的不同建置。歷史快照見 [SBOM 索引](../README.md)。

## 成品識別

| 項目 | SHA-256 |
| --- | --- |
| QiaoCapture-Windows-x64.zip（87,818,268 bytes） | `92b4ba3274258b60608fe84f193657d708d95353c53852e3979102a1437420ca` |
| QiaoCapture.exe（檔案及產品版本 2026.12.18） | `eb8647ad928e2e672f5ab53229ef573a3736d635d8a903a2f47e126072c41a69` |
| requirements-lock.txt | `5a588543be7c609fabef0099df2346b66bf69e0689af371d0a72b3e98e2d8ebf` |
| QiaoCapture.spec | `b4a81d06892568305454b6d18f7eb4f2af511b4b591ad975559dfc4fab24b3c7` |
| main.py | `17ccf67d1c8804dc1702b50182ffab084d271340e2400cbd8964982c8848e453` |
| updates.py | `d3a095476eaa635cf36d7529cc69e77045462485cee948bcf417c4627f70737b` |

## 清單與比對方法

| 檔案 | 範圍 |
| --- | --- |
| [python.csv](python.csv) | 40 個建置環境套件。記錄用途、依賴來源、版本、授權及封裝程式碼佐證。已安裝樹的雜湊按相對路徑排序，逐檔串接小寫 SHA-256、兩個空格、路徑和 LF，再對 UTF-8 內容求 SHA-256。使用安裝紀錄中存在的非 pyc 檔案，與 wheel 雜湊有別 |
| [native.csv](native.csv) | 345 筆原生檔案，依 zip 欄區分隨附 130 筆與環境另有 215 筆。路徑相對於 _internal 或 site-packages，EXE 位於根目錄。依 PE 版本、一般及延遲匯入、wheel 檔案紀錄與 COLLECT 清單比對 |
| [embedded.csv](embedded.csv) | 32 筆內嵌庫，其中隨附 24 筆。沿用相同 SHA-256 容器的建置及版本佐證，另查新 qjpeg.dll 的版本字串。host_sha256 代表容器，不是靜態庫獨立雜湊。未經完整上游靜態連結審計 |
| [zip-files.csv](zip-files.csv) | 339 個檔案，未壓縮總計 220,177,641 bytes。記錄每檔實際大小、SHA-256 與建置目錄比對結果 |

## 驗收紀錄

| 項目 | 結果 | 佐證與限制 |
| --- | --- | --- |
| 相依及資安掃描 | 通過 | 全新 .venv314-release，CPython 3.14.10、Essentials 與 shiboken6 6.12.1、urllib3 2.8.1、filelock 4.6.2。40 筆鎖定一致，pip check 通過，pip-audit 當次未報已知漏洞。無完整 PySide6 或 Addons 套件 |
| 建置與解壓 | 通過 | 分步執行鎖定安裝、測試、版本資源生成、PyInstaller 6.22.3 spec、授權收集及壓縮。ZIP CRC、SHA256SUMS、339 檔與建置及另行解壓目錄的 SHA-256 均相符。未執行整支 bat 的互動流程 |
| 原生相依 | 通過 | 86 DLL、43 PYD、1 EXE 均與收集來源相符。未發現缺失的 Qt6 一般或延遲匯入。保留 Qt6Core、Gui、Widgets、Network、Svg 及 qwindows、cv2.pyd、NumPy 核心 |
| 精簡 | 通過 | ZIP 檔名及 PYZ 模組未見 Virtual Keyboard、Multimedia、WebEngine 或 FFmpeg 後端。與舊版原生清單相比少 11 檔，含 Qt6VirtualKeyboard、輸入插件、PDF 及插件、Quick、QML、OpenGL 和 OpenCV 影音外掛。開發 wheel 仍有部分插件與 FFmpeg，zip=no；沒有從 wheel 手動刪檔 |
| EXE 啟動及結束 | 通過，有異常紀錄 | 一般使用者，第一次用縮減 PATH 的解壓環境啟動出現 Access is denied，未確認原因。保留一般環境重試成功，找到巧截圖 v2026.12.18 視窗、qwindows、Qt 與 cv2，關閉視窗後回傳 0。測試主機已安裝 Python |
| 自動化測試 | 通過 | `python -B -m unittest discover -s tests -v` 共 12 項通過。涵蓋框選／取消、重疊、重複表格、末段、失敗保留、預覽、PNG 回讀、更新偏好、異常回應、禁止元件與缺檔攔截 |
| Windows 擷取流程 | 通過，範圍有限 | 於原始碼環境用實體 Windows 視窗顯示合成圖。單螢幕 100%，MSS 首張 400×320 逐像素相符。移動至 110、220、330、440、453 列，註冊 Esc 並模擬 WM_HOTKEY，完成 400×773 拼接、預覽、PNG 另存重開，逐像素相符。未以人工按鍵或成品 EXE 完成整套操作 |
| 網路 | 部分通過 | 官方帳號空白，預設不建立查詢，更新測試使用模擬回應。原始目錄 EXE 啟動後一次 TCP 端點快照為 0，無法據此排除短暫 TCP、UDP 及 DNS 流量 |
| 授權文件 | 部分通過 | 包內有 LICENSE.txt、NOTICE.txt、CPython 授權、Qt LGPLv3 與 GPLv3 全文、SOURCES.md 及 40 筆收集紀錄。packageurl-python 由上游同版本 MIT 聲明補足，缺檔表空白。數量不能證明所有原生元件授權均已履行 |

## 使用者實測回報

2026/12/18，使用者回報「實際測試 OK」。本次記錄為候選版整體使用測試通過。未提供作業系統、測試步驟或逐項結果，以下專項驗收仍待確認。

## 發布前尚需完成

1. 在乾淨、未安裝 Python 的 Windows 10／11 一般帳戶從 ZIP 啟動，複核首次拒絕存取問題。實測 EXE 框選、實體 Esc／按鈕、不同 DPI、雙螢幕、輸入法、手動捲動、儲存及斷網操作。
2. 完整追蹤成品程序自啟動至退出的 DNS、TCP、UDP，分離背景系統流量。若設定官方來源，另測實際 GitHub 更新。
3. 核對圖示權利、Qt 與其他第三方庫的確切對應來源、所需修補與建置資料、Microsoft 執行庫及靜態庫的散布條件。實測相容 DLL 可替換與重新執行。
4. 複核 Python 3.14.10、OpenSSL 3.5.9、Expat 2.9.0、zstd 1.5.7 和 OpenCV 內嵌 libpng 1.6.57 等已知風險。詳見 [安全報告](../../SECURITY_UPDATE_REPORT.md)。本次精簡未處理這些元件。若任何成品變更，需重建、重新盤點及驗收。

尚未簽章或對外上傳。正式版應使用未曾發布的版本標籤，依 [發布檢查清單](../../RELEASE_CHECKLIST.md) 留存驗收證據。
