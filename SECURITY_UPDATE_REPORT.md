# 巧截圖資安更新報告

## 2026/12/24 v2026.12.24.3 建置與稽核

建置提交 `58ff08288d98b6fca56199ee02b75550e939e905`，ZIP SHA-256 為 `132e45c8cee69d59b5d1924299cdf3f4b95582238ed000cf2ce6d97656d2c734`。詳見[本次驗收](SBOM/rc3/README.md)及[逐檔清單](SBOM/rc3/manifest.json)。

39 個套件符合鎖定檔，`pip check` 和 15 項測試通過。建置時的 [pip-audit --strict 結果](SBOM/rc3/audit.json) 未列出已知漏洞。此結果僅涵蓋當次查詢的 Python 套件。CPython HTTP、pip 內建 urllib3、OpenCV 內嵌庫及原生元件仍待複核。EXE 未簽章，暫緩公開。

### 設定 GitHub 更新來源

目前原始碼已指定 `suhan1220/QiaoCapture`。舊紀錄中的空白帳號與成品雜湊只適用於先前建置。自動檢查預設關閉，主視窗關閉時取消尚未執行的啟動檢查。已用模擬回應測試，仍須在新 EXE 驗證預設離線、手動查詢及選用自動查詢的實際流量。

## 2026/12/24 第二個候選版移除 Pillow

[2026.12.24.2 驗收與成品識別](SBOM/rc2/README.md)。CVE-2026-137940 依移除相依處置。PNG 改由現有 Qt 寫出，建置時已取消單一漏洞例外。既有 ZIP 和舊環境的判定不變。其他安全及授權待辦仍保留，暫不公開發布。

## 2026/12/24 第三階段候選驗收

**2026.12.24.1 僅供內部測試，未核准正式發布。** [逐案複核與驗收](SBOM/stage3/README.md)／[成品清單](SBOM/stage3/manifest.json)／[授權缺口](THIRD_PARTY_LICENSES/REVIEW.md)。保留以下歷史紀錄，早期指令和未確認的版本判定不適用於新候選版。

CPython 已更新至 3.14.11。繼續列管 HTTP 回應解析、pip 內建 urllib3、Pillow ImageMath 與 OpenCV 內嵌庫。12/18 精簡版已採 Essentials、排除 OpenCV FFmpeg 外掛，本次加強 TOC、PYZ、成品與來源比對。未調整擷取、拼接或 UI 程式碼。

## 2026/12/18 精簡候選版實作與驗收

**建置成功，使用者回報整體實測通過，暫緩公開發布。** [本次 SBOM 與驗收明細](SBOM/v2026.12.18-92b4ba327425/README.md) 對應 ZIP SHA-256 `92b4ba3274258b60608fe84f193657d708d95353c53852e3979102a1437420ca`。下方歷史盤點的風險與版本請依成品雜湊區分。

- 保留舊 .venv314，在新 .venv314-release 將完整 PySide6 6.11.3 換為 [PySide6-Essentials 6.12.1](https://pypi.org/project/PySide6-Essentials/6.12.1/) 及同版 shiboken6。建置工具的 urllib3 已由 2.8.0 更新到 2.8.1。Python 仍為 3.14.10。未做同版 Essentials 6.11.3 的獨立 A/B 測試，因此成品差異包含版本與套件組合兩項變因。
- 由版控中的 QiaoCapture.spec 精確排除 OpenCV 影音外掛與不需要的 Qt 插件。壓縮前檢查必要元件，禁止非必要影音、WebEngine 及虛擬鍵盤項目。ZIP 已核實移除相關執行檔案，舊版 FFmpeg 兩案涉及的 OpenCV 外掛仍存在於本機 wheel。未將「發布包未隨附」視為上游已修補。
- 12 項測試、實體 Windows 測試圖擷取及拼接、解壓 EXE 啟動與正常結束通過。套件掃描沒有回報已知漏洞，原生元件、授權與完整實機驗收仍有待辦事項，詳見上方明細。

2026/12/18 的使用者回報未列明環境與個別情境。依 [發布檢查清單](RELEASE_CHECKLIST.md) 仍須驗證無 Python 主機、不同 DPI 與多螢幕、完整網路流量，並複核第三方散布條件及原生庫風險。版本異動見 [版本紀錄](CHANGELOG.md)。

## 2026/12/18 精簡實作前的維護紀錄（歷史快照）

**精簡實作前已確認授權與精簡方向。** 當時 `dist/` 未見可供複核的 EXE 或 ZIP。以下第二階段的雜湊、版本、SBOM 和相依模擬均為當時的快照，不得直接套用至其他建置。

| 範圍 | 已確認狀態 | 後續驗證 |
| --- | --- | --- |
| 自有程式碼 | 維持 [MIT](LICENSE)，免費提供並允許商用 | 核對圖示及其他素材的散布權利。整包另按實際元件查核 |
| Qt 授權 | 舊版 [SBOM](SBOM/native.csv) 列出 Qt6VirtualKeyboard.dll 及 qtvirtualkeyboardplugin.dll。[官方條款](https://doc.qt.io/qt-6/qtvirtualkeyboard-index.html) 為 GPLv3 或商業授權 | 優先在建置時排除非必要虛擬鍵盤庫、插件與 QML，確認未隨附或載入。若保留須另行審查授權 |
| Qt 精簡 | `requirements.txt` 仍指定完整 PySide6 6.11.3。更新功能已在 `updates.py` 匯入 QtNetwork | 先比較同版本 Essentials，再獨立評估升級。保留 QtCore、QtGui、QtWidgets、QtNetwork，依實測決定其餘插件 |
| 影音元件 | 已確認優先精簡非必要 FFmpeg、Multimedia、WebEngine 的方向 | 從建置來源調整，重查 ZIP、靜態庫及載入行為。不得以安裝 Essentials 推論 OpenCV 外掛也已排除 |
| 工具相依 | filelock 已從 4.2.10 更新到 4.6.2。先前查核舊清單命中 30 筆，更新後本機 pip check 通過，pip-audit 當次未回報已知漏洞 | 保留歷史 [filelock 清單](SBOM/filelock.csv)。urllib3 等上游公告仍須獨立追蹤 |
| 建置流程 | 已改由 `build_exe.bat` 讀取鎖定清單並核對環境。現行 lock 含 pip 26.3.1 與 filelock 4.6.2 | 精簡後重審鎖定差異，另存對應該次 ZIP 的 SBOM 與 SHA-256 |

**網路驗收補充**：目前 `GITHUB_OWNER` 留空。未設定來源、首次啟動及未啟用自動檢查且未手動查詢時，應無更新流量。設定來源並選用查詢時，僅允許預期的 GitHub 更新請求，驗證逾時及離線仍可截圖。使用者點擊下載後由外部瀏覽器開啟發布頁。此條取代舊版驗收表對更新查詢的無條件禁止。

發布時按 [第三方授權指引](THIRD_PARTY_LICENSES/README.md) 與 [發布檢查清單](RELEASE_CHECKLIST.md) 驗收。若授權文件、對應來源或實機回歸證據不足，暫緩發布。

## 2026/12/18 第二階段資安強化評估（歷史快照）

**建議暫緩將現有 ZIP 作為新版發布。** 它含有可精簡的 FFmpeg 外掛、待更新的 Python 執行環境與 Qt 函式庫，授權文件仍有缺口。未發現目前截圖流程直接讀取外部影片或呼叫網路影音解碼。版本命中、功能可達及實際利用是三個不同的判定。

本次僅讀取現有檔案、查閱官方資料並產出報告和 SBOM。未執行發布程式、安裝、更新、移除、改設定或重建。下列方案、命令及驗收均待核准。查核日期為臺北時間 2026/12/18，版本依當日可取得的正式發布紀錄，排除預發及已撤回檔案。

### 1. 查核對象與證據

「發布版」指工作區唯一的 `dist/QiaoCapture-Windows-x64.zip` 和其內的 onedir 程式。沒有外部發行簽章或下載紀錄可證明它等同使用者手上的版本。EXE 的 ZIP 時間欄位為 2026/11/16，僅供辨識。讀取 PyInstaller CArchive 中的 main 程式碼物件及 PYZ 常數，未執行內含程式。封裝版有 `begin`，未見現行 `register_escape`、`nativeEvent`。**兩版程式不同**，不能將工作區修正視為已發布。

| 檔案 | SHA-256 |
| --- | --- |
| 發布 ZIP | `478d3b64277f2fe19a2baba2338be996ede0cfe846ae30c6c696330a3b2cc5c7` |
| QiaoCapture.exe | `015a993ab96bc7731d08c3007723e51a232377ab1daf5e809e27dfaf153c42c7` |
| 現行 main.py | `0cfe9ddc5a219ce83548ba88b59461f4897ea92e06db02cd965d8df58aa3a817` |
| requirements-lock.txt | `69caec7679c5fcadf9907c704e95f750f7e0abd4b0b919c7acdf5445e9e38431` |

ZIP CRC 檢查通過，345 個非目錄檔案逐檔比對 `dist/QiaoCapture` 一致。141 個 PE 檔案亦與 `COLLECT-00.toc` 對應來源 SHA-256 相符。ZIP 的 lock 與目前紀錄相符，但它是建置環境快照。判定封裝版本另依 PYZ、PE、原生建置資訊及相同雜湊的 wheel 安裝紀錄。官方最新版、個案修補門檻及建議目標分列如下，均無全域安全保證。

### 2. 版本與處置矩陣

| 元件 | 本機 | 發布程式實證 | 官方最新正式版 | 已確認修補範圍 | 建議目標及重包需求 |
| --- | --- | --- | --- | --- | --- |
| [CPython](https://www.python.org/downloads/) | 3.14.10 x64 | python314.dll 3.14.10 | 3.15.3，3.14 線 3.14.11 | [3.14.11](https://docs.python.org/3.14/whatsnew/changelog.html#python-3-14-11-final) 修補 CVE-2026-119170、CVE-2026-124851 等 | 優先 3.14.11 x64，維持 cp314，重建環境並重包 |
| [PySide6](https://pypi.org/project/PySide6/)／[Qt](https://www.qt.io/blog/qt-6.12.1-released) | 完整套件、Essentials、Addons、shiboken6 均 6.11.3 | PYZ 6.11.3，Qt6Core 6.11.3.0，另有 Addons 的 PDF、虛擬鍵盤 | 6.12.1 | [Qt 公告](https://wiki.qt.io/List_of_known_vulnerabilities_in_Qt_products) 列 QtNetwork CVE-2026-116337 修於 6.8.10、6.12.1，未確認 6.11.3 已回補 | Essentials + shiboken6 6.12.1 候選，跨次版本需回歸並重包 |
| [urllib3](https://github.com/urllib3/urllib3/releases/tag/2.8.1) | 2.8.0 | 未見程式碼 | 2.8.1 | 2.8.1 修補 CVE-2026-141412 至 141415 | 優先 2.8.1，僅工具環境免重包 |
| [Pillow](https://pypi.org/project/pillow/) | 13.0.0 | PIL._version 13.0.0 及相符 PYD | 13.0.0 | [GHSA-78g4-xqwv-q3g8](https://github.com/python-pillow/Pillow/security/advisories/GHSA-78g4-xqwv-q3g8) 列 13.0.0 已修 | 保留 13.0.0，換 wheel 須重包 |
| [opencv-python-headless](https://pypi.org/project/opencv-python-headless/) | 4.14.0.94 | cv2.pyd 4.14.0 與本機 wheel 同檔，FFmpeg n7.1 | 5.1.0.95，4.x 查得 4.14.0.94 | FFmpeg 7.1.4／7.1.6 分別修兩案，未證實有同等修補的 4.x wheel | 保留 4.14.0.94 試排外掛，重包。暫不跨 5.x |
| [NumPy](https://github.com/numpy/numpy/releases/tag/v2.5.5) | 2.5.5 | PYZ 及 METADATA 2.5.5 | 2.5.5 | 本次未查得需再升級的對應修補版 | 保留，變更須驗證 cv2 ABI 及重包 |
| [mss](https://pypi.org/project/mss/) | 10.2.0 | PYZ 10.2.0 | 10.2.0 | 本次未確認更高修補門檻 | 保留，變更須重測多螢幕與重包 |
| [PyInstaller](https://pypi.org/project/pyinstaller/) | 6.22.3 | 含啟動器與執行掛鉤，依建置紀錄推定 6.22.3，未獨立解出版本 | 6.22.3 | [GHSA-9fxf-4qw3-ghmr](https://github.com/pyinstaller/pyinstaller/security/advisories/GHSA-9fxf-4qw3-ghmr) 於 6.22.1 修補高權限執行相關問題 | 保留 6.22.3，換啟動器或掛鉤須重包 |
| [filelock](https://py-filelock.readthedocs.io/en/latest/changelog.html) | 4.2.10 | 未見程式碼 | 4.6.2 | PyPI 30 筆修補至 4.3.0，另有上游 4.3.3、4.4.2 修補 | 優先試 4.6.2，工具環境免重包 |

#### 安全公告與觸發條件

- **Python 及原生庫**。3.14.10 的 hashlib 在特定 FIPS 設定下有 CVE-2026-119170。ZIP 內 `_zstd.pyd` 含 1.5.7、`pyexpat.pyd` 含 2.9.0、libcrypto 含 OpenSSL 3.5.9。壓縮輸入、XML 解析或 TLS 功能須實際被調用才會觸及相關程式。3.14.11 的 Windows 建置改用 zstd 1.6.0、Expat 2.11.0、OpenSSL 3.5.10，涵蓋 CVE-2026-124851、CVE-2026-124317、CVE-2026-128241 及多項 TLS／QUIC 修正。候選 ZIP 須再次驗出版本。[3.14.10 配置](https://github.com/python/cpython/blob/v3.14.10/PCbuild/get_externals.bat)／[3.14.11 配置](https://github.com/python/cpython/blob/v3.14.11/PCbuild/get_externals.bat)／[OpenSSL 修補說明](https://openssl-library.org/news/openssl-3.5-notes/)
- **Qt**。Qt6Network.dll 實際存在，連線至惡意 HTTP 伺服器時才有上述資源耗盡風險。未見程式主動發送 HTTP，仍需執行期驗證。6.11.3 已達 CVE-2026-82292 的修補門檻，這不能推論它已涵蓋其他公告。Qt Multimedia 隨附 FFmpeg 7.1.5 僅在本機，個案判定見下方 12/17 明細。
- **OpenCV 仍有獨立風險**。排除 FFmpeg 後，cv2.pyd 內建的 libpng 1.6.57 仍落在 [GHSA-qvg3-h654-xq3j](https://github.com/pnggroup/libpng/security/advisories/GHSA-qvg3-h654-xq3j) 版本範圍，1.6.59 修補特製 PNG 壓縮中繼資料讀取問題。另有 OpenJPEG 2.5.3，須查明 OSV-2025-219 回補狀態。現行程式輸入為螢幕像素，PNG 由 Pillow 寫出，未見 cv2.imread／imdecode 或 JPEG 2000 輸入。Pillow 的修補聲明不能套用到 OpenCV。等待上游建置證據或另評估受控重編，不能以更換外部 DLL 修補靜態內容。
- **開發與稽核環境**。pip-audit → requests 2.34.2 → urllib3 2.8.0。PyPI 當次回傳 0 筆，但 12/15 上游公告分別涉及 [代理標頭外洩](https://github.com/urllib3/urllib3/security/advisories/GHSA-rhw4-jf8v-p749)、[gzip 資源耗盡](https://github.com/urllib3/urllib3/security/advisories/GHSA-8qhf-47q9-4g2j)、[負數區塊長度](https://github.com/urllib3/urllib3/security/advisories/GHSA-3964-798m-7ccq)、[Brotli 迴圈](https://github.com/urllib3/urllib3/security/advisories/GHSA-c576-wqhc-7pm8)。代理、分塊與壓縮回應視工具路徑而定，未見 brotlicffi。[CVE-2026-103995](https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/103xxx/CVE-2026-103995.json) 另涉及 CPython HTTPResponse.read，尚未確認 3.14 分支完整修補，不能只更新 urllib3 就結案。requests 允許 urllib3 2.8.1，[2.33.0](https://requests.readthedocs.io/en/latest/community/updates/) 已修 CVE-2026-25645。
- pip-audit → CacheControl[filecache] → filelock。鎖檔被其他帳號改名、置換或導向連結時有風險，特定鎖類型及平台須逐案確認。除 [PyPI 回傳清單](SBOM/filelock.csv)，另查到 [4.3.3](https://github.com/tox-dev/filelock/security/advisories/GHSA-fc9f-wpf7-548x)、[4.4.2](https://github.com/tox-dev/filelock/security/advisories/GHSA-wr33-425q-xc9r) 及 [Windows 非同步鎖](https://github.com/tox-dev/filelock/security/advisories/GHSA-x9cq-qqfm-8972) 公告。4.6.2 符合現有下限，待測快取及並行稽核。
- 已對 42 個本機 distribution 查詢 PyPI 正式發行紀錄與各已裝版本 JSON 的非撤回漏洞，逐列附查詢網址。另複核 [NumPy](https://github.com/numpy/numpy/security/advisories)、[mss](https://github.com/BoboTiG/python-mss/security/advisories)、[OpenCV](https://github.com/opencv/opencv/security/advisories)、[Pillow](https://github.com/python-pillow/Pillow/security/advisories)、[PyInstaller](https://github.com/pyinstaller/pyinstaller/security/advisories)、[pip](https://pip.pypa.io/en/stable/news/) 與 [setuptools](https://setuptools.pypa.io/en/latest/history.html) 等上游。未逐一完成全部間接套件的上游歷史公告及靜態庫回補審計。查無命中僅代表資料源當次結果。pip 26.3.1 屬維護候選，未認定為必要安全修補；其餘無明確更新依據者先維持 SBOM 所列版本。

### 3. 精簡方案與回退條件

#### A. 精確排除 OpenCV 外掛，優先獨立驗證

- 現有 `cv2.pyd` PE 一般及延遲匯入未直接列入該 DLL。程式只用色彩轉換、差異、模糊、模板匹配及極值定位。預估精簡可行，可少收 30,518,784 bytes 的未壓縮檔案。動態探測行為仍須實測，未來若加入 VideoCapture、VideoWriter 或影音後端將需重評。
- 核准後才將專案 spec 納入版控，於 `.gitignore` 的 `*.spec` 後例外保留 `!/QiaoCapture.spec`。目前 `build_exe.bat` 傳入 main.py，會重新產生 spec。應改用受審查的 spec 作為唯一打包入口，保留圖示、資料、windowed 及 onedir 等既有設定。[PyInstaller spec 說明](https://pyinstaller.org/en/stable/spec-files.html)
- 以下為設計草案，位置在 Analysis 完成後、COLLECT 前。用目的路徑及來源檔名雙重比對，直接篩選 TOC。若建置結果移動、改名、重複或收成 data，停止並人工複核。不可用 `excludes=['cv2']` 或泛刪 DLL。

```python
from pathlib import PureWindowsPath

target = PureWindowsPath("cv2/opencv_videoio_ffmpeg4140_64.dll")
matches = [item for item in a.binaries if PureWindowsPath(item[0]) == target]
if (len(matches) != 1 or matches[0][2] != "BINARY"
        or PureWindowsPath(matches[0][1]).name.lower() != target.name):
    raise RuntimeError("Review OpenCV video plugin inventory")
a.binaries = [item for item in a.binaries if item != matches[0]]
if not any(PureWindowsPath(x[0]) == PureWindowsPath("cv2/cv2.pyd")
           for x in a.binaries):
    raise RuntimeError("Missing cv2.pyd")
```

另查 a.datas、最終目錄和 ZIP 是否有其他同類影音副本。若測試失敗，停止交付候選檔，回到原始受控建置設定重現，保留舊版供比對。**不手動刪除成品 DLL，也不混用其他 wheel 的二進位檔。**

#### B. 以 Essentials 取代完整 PySide6，有條件可行

`main.py:13–15` 與封裝入口只匯入 QtCore、QtGui、QtWidgets。現有 PYZ 中出現模組名稱字串不代表已載入。查 [Essentials 6.12.1](https://pypi.org/project/PySide6-Essentials/6.12.1/) 有 Windows x64 abi3 wheel，需與同版 shiboken6 和 CPython 3.14 一起實測。先在隔離環境比較 6.11.3 完整版與同版 Essentials，再單獨驗證 6.12.1。6.11.3 對照環境不得視作發布目標。

| 6.11.3 安裝清單與 PE 實證 | 對候選版的處置 |
| --- | --- |
| Addons 提供 Qt6Multimedia、WebEngineCore、FFmpeg，三者均未進現有 ZIP | 精簡主要降低開發環境暴露。用乾淨環境避免舊 Addons 殘留 |
| ZIP 內 Essentials 的 qpdf.dll 匯入 Addons 的 Qt6Pdf.dll，qtvirtualkeyboardplugin.dll 匯入 Qt6VirtualKeyboard.dll | 檢查新版本 RECORD 及插件相依。若仍缺相依，另案精確排除不需要的插件，或保留同版完整套件。需測 PDF 圖片插件、輸入法及虛擬鍵盤影響 |
| Essentials 仍有 QtNetwork、QML、Quick 等，ZIP 亦有平台、輸入、TLS、影像插件 | 不保證改套件即可刪除這些元件。保留 qwindows、樣式、圖示、顯示等相依。核對一般與延遲匯入，加上 QT_DEBUG_PLUGINS 執行紀錄 |

#### C. 既有建置清單的唯讀模擬結果

以記憶體中的 `build/QiaoCapture/COLLECT-00.toc` 副本及 [原生檔案清單](SBOM/native.csv) 模擬，未執行 PyInstaller。TOC 明細數量與最終 ZIP 檔案數不同，因為此步驟尚未複製授權等附件。

| 查核 | 觀察結果 | 實作時的驗證重點 |
| --- | --- | --- |
| OpenCV 精確比對 | 278 筆收集項目中只有 1 筆符合目標路徑、來源檔名及 BINARY 類型。模擬後剩 277 筆，仍有 cv2.pyd。141 個 PE 的一般與延遲匯入均未直接參照此外掛 | 本機 hook-cv2.py 會收集 cv2 動態函式庫，須於 Analysis 後過濾。仍要觀察動態探測與實際運行 |
| Qt 相依追蹤 | 模擬不提供兩個 Addons DLL 時，直接缺少相依的是 qpdf.dll、qtvirtualkeyboardplugin.dll。延伸檢查未發現其他 PE 匯入這兩個插件 | 本機 PyInstaller 6.22.3 的 `utils/hooks/qt/__init__.py` 第 542–567 行會檢查插件的 Qt 相依。先觀察是否自動略過，勿預先擴大排除清單 |
| 建置前提 | 本次沙箱內 `py -0p` 未列出直譯器，預設 python 指向 Python312，專案 .venv314 可啟動 3.14.10 | 先驗證候選直譯器的實際路徑、版本、架構。不可將 launcher 查無結果推論為主機未安裝 Python |

以上只驗證既有清單的篩選邏輯。換用 6.12.1 或其他 wheel 後須重新盤點，尚未證明新版套件能啟動或正確截圖。

#### D. 核准後才可執行的候選更新指令

下列 PowerShell 供隔離 Windows x64 測試機使用。先依 [Python 3.14.11 發行頁](https://www.python.org/downloads/release/python-31411/) 取得官方 x64 安裝程式，核對來源與簽章。以新資料夾進行測試，保持現有 .venv314 與 dist 不變。每一步失敗即停止。實際整合前須另外核准更新兩份 requirements、建置入口及鎖定流程。

```powershell
# 已下載官方安裝檔時，於其所在目錄執行
.\python-3.14.11-amd64.exe
py -3.14 -c "import sys,struct; assert sys.version_info[:3] == (3,14,11) and struct.calcsize('P') == 8"
# 在隔離的專案副本根目錄執行
py -3.14 -m venv .venv-review
$py = '.\.venv-review\Scripts\python.exe'
& $py -m pip install --only-binary=:all: "pip==26.3.1"
& $py -m pip install --only-binary=:all: "PySide6-Essentials==6.12.1" "shiboken6==6.12.1" "opencv-python-headless==4.14.0.94" "numpy==2.5.5" "mss==10.2.0" "Pillow==13.0.0"
& $py -m pip install --only-binary=:all: "pyinstaller==6.22.3" "pyinstaller-hooks-contrib==2026.10" "pip-audit==2.10.1" "urllib3==2.8.1" "filelock==4.6.2"
& $py -m pip check
& $py -m pip_audit
& $py -m pip freeze
& $py -c "from PySide6 import QtCore,QtGui,QtWidgets; import cv2,numpy,mss,PIL; print(QtCore.qVersion(),cv2.__version__)"
# 限 spec 已調整、審查及核准後，僅示範 PyInstaller 步驟
& $py -m PyInstaller --noconfirm --clean QiaoCapture.spec
```

以上試驗指令未鎖定全部間接版本，發行前需比對解析結果、確認 wheel SHA-256、審查新版 SBOM，再完成授權收集及 ZIP 步驟。若無匹配 wheel 或 hook 支援，停止測試並重新選版。run.bat／build_exe.bat 使用 .venv314 與完整 PySide6，不能用來證明此隔離試驗成功。第二階段盤點時的建置腳本會覆寫 lock，該行為已於後續維護中移除。建議另案統一 security.yml 的 Python 3.12、security_check.bat 的 .venv 和實際 3.14 環境。稽核工具與打包環境可分離，移除前須另查 Pillow 等選用的間接匯入。

### 4. SBOM 快照與範圍

以下 CSV 均為 UTF-8，屬本次檔案與元件盤點。未下載原始 wheel，未宣稱已完成供應商來源驗證或完整靜態鏈結還原。

| 清單 | 內容及判讀 |
| --- | --- |
| [Python 套件](SBOM/python.csv) | 42 筆，含 lock 外的 pip。列出本機版本、PyPI 正式版、候選目標、用途、直接依賴它的套件、授權、程式碼是否進 ZIP 及公告查詢連結。pypi_hits 不含另外查到的上游公告 |
| [ZIP 全檔](SBOM/zip-files.csv) | 345 檔，含 EXE、PYZ 所在的主檔、其他二進位、授權及資源的檔案大小與實際 SHA-256。資料夾項目不列入 |
| [原生檔案](SBOM/native.csv) | 515 筆，ZIP 內 97 DLL、43 PYD、1 EXE，另列 site-packages 未隨附的 374 個 DLL／PYD。路徑相對於 _internal 或 site-packages，EXE 在根目錄。含 PE 檔案版、來源、一般及延遲匯入、授權提示與 SHA-256 |
| [內嵌元件](SBOM/embedded.csv) | 32 筆，依 OpenCV 建置資訊、FFmpeg 配置、Pillow features、二進位字串或 [CPython 建置設定](https://github.com/python/cpython/blob/v3.14.10/PCbuild/python.props) 分級。host_sha256 是容器檔雜湊，靜態庫未分離，無獨立檔案雜湊 |
| [filelock 個案](SBOM/filelock.csv) | PyPI 對 4.2.10 所列 30 筆 GHSA、CVE 及個別修補版。額外公告見第 2 節 |

- **執行**：CPython 由 python314.dll 等檔提供。直接依賴 PySide6、mss、NumPy、OpenCV、Pillow。shiboken6 6.11.3、charset-normalizer 3.5.2、defusedxml 0.7.1 的程式碼也在 PYZ。PySide6 是集合套件，實際依 Essentials 和 Addons 檔案辨識。
- **開發及建置**：沒有獨立開發需求檔。run.bat 共用執行依賴，pip、pip-audit 及其相依用於安裝及稽核。PyInstaller、hooks、pefile、altgraph 等服務建置。部分套件跨用途，required_by 反映套件宣告，不代表執行時呼叫。只有授權或 lock 的條目不算程式碼隨附。
- **雜湊口徑**：installed_tree_sha256 取本機 distribution.files 中存在的非 pyc 檔案，以相對路徑字串排序，串接每檔小寫 SHA-256、兩個空格、相對路徑及 LF，以 UTF-8 再算 SHA-256。不得當成 wheel 雜湊。PE 數值版本可能經過編碼，以函式庫字串及套件中繼資料交叉判定。
- **缺口**：libvpx、libaom 精確提交，OpenH264 是否於執行期額外載入，Qt PDF、影像外掛、OpenGL 軟體渲染器及其他內嵌依賴完整清單均待供應商 SBOM 或建置記錄。license_hint 是來源套件或初步授權線索，不能代替各檔案條款。ZIP 內 PySide6 系列和 shiboken6 的收集目錄只見 LicenseRef-Qt-Commercial.txt，MISSING_LICENSE_FILES.txt 另列 packageurl-python 0.17.6。須按實際散布內容及授權途徑補核，稽核工具專屬套件可記錄未散布的證據。

### 5. 發布驗收計畫（全數待執行）

使用無 Python、無開發工具的乾淨 Windows 10／11 x64 測試機，一般帳戶、完整解壓 ZIP。依序比較同源未精簡版、僅排 FFmpeg 版、Essentials 版與合併候選版。每版留存 ZIP 雜湊、系統版本、顯示縮放、結果及失敗紀錄，使用不含個資的固定測試圖。

| 項目 | 操作與合格標準 |
| --- | --- |
| 啟動與權限 | 桌面及中文含空白路徑啟動，無 UAC 提升、缺 DLL、插件載入失敗或崩潰。離線可完整操作，結束後程序退出 |
| 框選 | 單雙螢幕、負座標、100%／150% 縮放下框選，像素邊界與測試圖一致。Esc 取消、過小重選均可返回 |
| 一般截圖 | 以長截圖流程只取首張，不捲動即完成。確認尺寸、色彩及內容與基準一致，沒有提示或控制視窗入鏡 |
| 手動長截圖 | 擷取含編號行的長頁，逐段捲動並停穩。分別用其他視窗中的 Esc 與完成按鈕，兩者都保留已收錄畫面。測快捷鍵衝突、結束釋放及重複擷取 |
| 重疊與拼接 | 固定步距、重複紋理、低紋理、固定列、過大跳動各測。可匹配樣本無漏行、重行及接縫錯位，高度為首張加各新增段。不可匹配應警告並保留先前畫面 |
| 預覽與 PNG | 捲至首尾檢查，另存中文路徑並用獨立檢視器重開，核對寬高及解碼像素。取消儲存、無寫入權限時應可恢復 |
| 網路 | 聯網環境先記錄閒置基線，再以程序樹、DNS 及 TCP／UDP 事件追蹤啟動至退出。合格為應用程式無主動對外連線或解析，另做斷網回歸。區分系統背景與安裝稽核流量 |
| 二進位及外掛 | 比對 TOC、ZIP、執行載入模組和插件日誌。不得含或另行載入 OpenCV FFmpeg、Qt Multimedia／WebEngine、avcodec、avformat、avutil、swscale、swresample 等非必要影音元件。cv2.pyd、NumPy、Qt 平台及必要圖像元件正常，無未解匯入 |
| 授權及發布 | 核對 LICENSE、NOTICE、Qt／shiboken、OpenCV、Pillow、NumPy、Python、Microsoft 執行庫與靜態庫文件、必要來源資訊及授權清單。逐筆處理缺漏，歸檔新版 SBOM、pip check、pip-audit、公告差異及核准紀錄 |

任一必要功能退化、非預期外連、影音元件殘留、授權缺口或未處理高風險發現時，暫緩發布，保存失敗證據。後續決策與網路驗收條件見本報告開頭。

---

## 2026/12/17 影音元件查核

**發布包含有兩案可能受影響的 OpenCV 外掛。現行功能未發現可觸發任一漏洞的呼叫路徑。** 保留追蹤，未認定已修補。Qt 的 FFmpeg 僅見於開發環境，兩案的版本判定不同。

2026/12/18 依工作區現有 Windows x64 檔案補核。範圍包括 `.venv314`、`main.py`、PyInstaller 建置清單、`dist/QiaoCapture/` 及 `dist/QiaoCapture-Windows-x64.zip`。採唯讀靜態盤點，未執行影音測試、修改程式或打包設定、安裝或升級套件、替換或移除 DLL、重新打包。

### 官方公告與觸發前提

兩案均於 2026/12/17 公布。下列修補版本依 FFmpeg 各分支分列，分數採 CVSS 4.0。

| CVE | 分數 | 觸發前提與影響 | 修補版本 |
| --- | ---: | --- | --- |
| [CVE-2026-154751](https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/154xxx/CVE-2026-154751.json) | 6.9 | 應用程式將含過大量化表的 RTP/JPEG 封包交給 libavformat 的 `rtpdec_jpeg.c` 解封包，可造成堆疊緩衝區溢位。[修補量化表長度檢查](https://github.com/FFmpeg/FFmpeg/commit/91d29be49a5b0f19dc888ec2d60f6776387d15b8) | 4.4.7、5.1.9、6.1.5、7.1.4、8.0.2、8.1.1 |
| [CVE-2026-154763](https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/154xxx/CVE-2026-154763.json) | 6.8 | libavcodec 的 `dirac_decode_data_unit()` 解碼特製 Dirac 影片時，單一資料單元超過約 256 MiB 可使位元數計算整數溢位，引發空指標存取及程式崩潰。本機影片亦可觸發。[修補位元讀取器初始化檢查](https://github.com/FFmpeg/FFmpeg/commit/da555d4caaa2b9a71eef85a46b1ec727286a8be8) | 5.1.11、6.1.7、7.1.6、8.0.4、8.1.4、9.0.3 |

### 元件適用性

| 元件及位置 | CVE-2026-154751 | CVE-2026-154763 |
| --- | --- | --- |
| OpenCV 隨附 FFmpeg，開發環境及發布包均有 | n7.1 早於 7.1.4，可能受影響 | n7.1 早於 7.1.6，可能受影響 |
| Qt Multimedia 隨附 FFmpeg，僅開發環境有 | 7.1.5 已達 7.1.4 修補門檻 | 7.1.5 低於 7.1.6，屬受影響版本 |

**OpenCV。** `opencv-python-headless==4.14.0.94` 的 wheel 安裝清單 `RECORD` 和 `build/QiaoCapture/COLLECT-00.toc` 均列出 `cv2/opencv_videoio_ffmpeg4140_64.dll`。虛擬環境、發布目錄及 ZIP 內該檔 SHA-256 均為 `131d7657a173f659de69e1e331916e4a9c0d8cf7bde7201a6988af6056b94853`。

- DLL 檔案版本為 2024.11.0。實測 MD5 `84757ed0f16ddedce99227529d3165e9` 與 [OpenCV 4.14.0 的 BIN64 設定](https://github.com/opencv/opencv/blob/4.14.0/3rdparty/ffmpeg/ffmpeg.cmake) 相符。對應的 opencv_3rdparty 提交 `bd9418020a5c342be979c56d6e6434261959d3af` 於[來源腳本](https://raw.githubusercontent.com/opencv/opencv_3rdparty/bd9418020a5c342be979c56d6e6434261959d3af/ffmpeg/download_src.sh)指定 FFmpeg 標籤 `n7.1`。未取得兩項修補另行回補至此二進位檔的證據。
- `cv2.pyd` 內建置資訊顯示 `FFMPEG: YES (prebuilt binaries)`，與[上游版本清單](https://raw.githubusercontent.com/opencv/opencv_3rdparty/bd9418020a5c342be979c56d6e6434261959d3af/ffmpeg/ffmpeg_version.cmake)一致，含 avformat 61.7.100、avcodec 61.19.100、avutil 59.39.100、swscale 8.3.100。
- 外掛內有 MinGW-w64 交叉編譯、`--enable-static`、`--enable-libopenh264`、`--enable-libvpx`、`--enable-libaom` 等設定，PE 匯入表未見獨立 FFmpeg DLL，支持 FFmpeg 靜態連入該外掛的判斷。另見 `RTP/JPEG type`、`rtsp`、`libavcodec/diracdec.c` 字串。**`--disable-filters` 和 `--disable-bsfs` 無法排除這兩案**，漏洞分別位於解封包器和解碼器。字串只作元件佐證，無法證明程式實際呼叫。

**Qt。** PySide6／Qt 6.11.3。依 `PySide6_Addons` 的 `RECORD` 及 PE 匯入表，`PySide6/plugins/multimedia/ffmpegmediaplugin.dll` 動態匯入 `Qt6Multimedia.dll` 及下列五個函式庫。

| DLL | 檔案版本 |
| --- | --- |
| avformat-61.dll | 61.7.103 |
| avcodec-61.dll | 61.19.101 |
| avutil-59.dll | 59.39.100 |
| swresample-5.dll | 5.3.100 |
| swscale-8.dll | 8.3.100 |

avformat、avcodec、avutil 均含 `FFmpeg version 7.1.5`、`/c/FFmpeg-n7.1.5/build/msvc/installed` 及 `--toolchain=msvc --enable-shared --disable-static --enable-network`。此組採動態連結，未核實 Qt 使用的確切原始碼提交。發布目錄與 ZIP 均有 Qt6Core 6.11.3.0，未見 Qt Multimedia、其 FFmpeg 外掛或上列五個 DLL。

### 程式呼叫路徑

- 現行 `main.py` 的 MainWindow.grab、begin_capture、sample 透過 MSS 擷取螢幕像素，再由 NumPy 和 OpenCV 轉換色彩。即使畫面正在播放影片，巧截圖取得的仍是已顯示的像素。
- `Stitcher` 以灰階、差異、模糊、模板比對及 NumPy 串接完成拼接。`to_pixmap`、`Preview` 以 QImage、QPixmap 預覽，Pillow 寫出 PNG。
- 檢視入口與匯入模組，未見 RTP 接收、RTSP 工作階段、網路影音串流、影片檔輸入、Dirac 解碼，亦未見 `cv2.VideoCapture`、Qt Multimedia、QMediaPlayer 或直接呼叫 FFmpeg。RTSP 需進一步將 RTP/JPEG 交給受影響的解封包器才涉及第一案。日後加入影片或串流輸入時須重評兩案。

### 第一階段紀錄（更新建議以第二階段矩陣為準）

1. `QiaoCapture.spec` 目前使用 `excludes=[]` 並收集 `a.binaries`。下次獲准打包時，可優先評估從收集清單精確排除 OpenCV 的影音外掛，保留 `cv2.pyd` 和影像處理相依檔，並維持 Qt 影音元件未隨附的狀態。此舉可一併移除外掛內靜態連結的 FFmpeg。
2. 排除後須在乾淨 Windows x64 環境驗證啟動、框選截圖、連續捲動拼接、預覽、PNG 儲存與重開，並複核 ZIP 清單。本次未實測排除後的相容性。
3. 本次尚未確認有涵蓋兩案修補的新版 OpenCV 4.x 安全 wheel。維持現版，不自行替換 DLL 或跨版本升級。後續依上游來源、建置資訊和實際隨附檔重新核對。
4. 第一階段所列 Python 3.14.10、PySide6／Qt 6.11.3、Pillow 13.0.0、urllib3 2.8.0 為當時本機版本。個案修補及建議目標見第二階段第 2 節。依 `SECURITY.md` 保留每日臺北時間 23 時的 pip-audit 排程，另追蹤原生影音元件。
