# 巧截圖（QiaoCapture）

[English](README_EN.md) · [隱私權政策](PRIVACY.md) · [Code signing policy](CODE_SIGNING.md)

**不只瀏覽器，其他 Windows 軟體也能嘗試捲動長截圖。**

巧截圖是一款免費、免登入、以本機執行為主的 Windows 手動長截圖工具。它源於日常製作**系統測試文件、操作手冊及工作報告**的需求：有時要截取的內容在桌面軟體、對話框或獨立捲動區塊裡，不能使用瀏覽器內建的「整頁截圖」，只能一張張截圖再手工拼接。巧截圖希望減少這些重複工作。

## 目前版本：v2026.12.24.3

支援單張截圖、手動捲動長截圖及無損 PNG 儲存。所有截圖均在本機處理，無須登入。可手動查詢 GitHub 版本更新，自動檢查預設關閉。

目前 [GitHub Release](https://github.com/suhan1220/QiaoCapture/releases/tag/v2026.12.24.3) 的 Windows ZIP 來自 `58ff082`，EXE 未簽章。標籤指向的 `309a9dd` 已修正等待時間的上下箭頭，原 ZIP 尚未包含該修正。實機、安全及授權審查仍有待辦事項。

[使用方式](#使用方式) · [快速建置](BUILD_FIRST.txt) · [版本紀錄](CHANGELOG.md) · [測試與驗收結果](SBOM/rc3/README.md) · [發布說明](RELEASE_NOTES.md) · [資安更新報告](SECURITY_UPDATE_REPORT.md)

## AI 協作開發與圖示設計

專案維護者負責規劃功能、實測與發布決策，開發時使用 OpenAI Codex 協助撰寫程式、建立回歸測試、查核相依套件及整理文件。維護流程見 [AGENTS.md](AGENTS.md)。

巧截圖的應用程式圖示由維護者與 ChatGPT 討論設計構想後，透過 ChatGPT 生成並選定使用。詳見[圖示來源與使用說明](assets/ASSETS_LICENSE.md)。本專案獨立維護，未獲 OpenAI 官方贊助或背書。

**使用巧截圖無須 AI 帳號或 API 金鑰。** 程式在本機比對相鄰畫面的重疊區域，完成拼接和 PNG 儲存，不會將截圖傳送給 AI 服務。

## 特色

- **不限於瀏覽器網頁**：可選取 Windows 螢幕上的區域，嘗試擷取桌面應用程式、瀏覽器、文件閱讀器及彈出視窗中的可捲動內容；不依賴網頁 DOM 或瀏覽器擴充功能。
- **手動捲動、連續擷取**：由使用者控制捲動速度與位置，適合測試畫面、操作流程、長表單等紀錄需求。
- **智慧重疊拼接**：比對連續截圖的重疊區域，減少重複內容；提供「智慧排除重複區塊」選項。
- **完成後預覽**：儲存前先檢查長圖是否有遺漏、錯位或重複。
- **PNG 輸出、本機處理**：截圖在本機處理，無須註冊帳號或上傳至雲端。
- **免安裝 ZIP**：Windows ZIP 版解壓縮後即可啟動，不需另外安裝 Python。

## 使用方式

1. 將目標畫面捲動至最上方。
2. 點選 **選取截圖區域**，框選實際會捲動的內容，盡量避開固定工具列。框選時按 **Esc** 可取消選取。
3. 點選 **開始長截圖**，在提示視窗選擇 **開始擷取**。每次緩慢捲動少於半個畫面，稍作停頓。
4. 捲到最後一段，等畫面停穩後按 **Esc** 完成擷取。程式會嘗試補抓末段並預覽結果，保留已擷取的內容。若快捷鍵無法使用，請從工作列返回巧截圖，點選 **完成並預覽**。檢查接縫和末段後儲存 PNG。

若畫面還在移動就被擷取，可調高「畫面穩定等待時間」（預設 650 ms，可設 300 至 2,000 ms）。若接縫重複或缺行，請縮小每次捲動的距離，並重新框選以避開固定標題列。

> **小提醒**：捲動時請保持畫面穩定，儲存前確認拼接結果。

## 開發與修正後測試（run.bat）

修改 `main.py` 後，儲存檔案並關閉正在執行的巧截圖。直接雙擊專案根目錄的 `run.bat`，或在該目錄開啟 PowerShell 執行以下指令。

```powershell
.\run.bat
```

腳本會檢查 Python 3.14、建立或沿用 `.venv314-release`，依 `requirements.txt` 安裝執行套件並以 `requirements-lock.txt` 限制版本，再啟動目前的 `main.py`。首次使用或缺少套件時需要連網，無須手動啟用虛擬環境。

每次修正後，重新執行 `.\run.bat` 即可測試最新程式碼。先重做原本出問題的操作，再框選區域、捲動擷取、按 **Esc** 完成預覽，並儲存 PNG 檢查結果。若啟動失敗，可在命令列視窗查看錯誤訊息。

**開發期間不必每次重新打包。** `run.bat` 不會更新 `dist` 裡的 EXE 或 ZIP。要測試免安裝版或準備發布時，再執行 `.\build_exe.bat`。

## 在 Windows 建置免安裝版

請在 Windows 10／11 x64 準備 Git、CPython 3.14.11 x64 和 Python 啟動器。套件安裝和資安稽核需要網路。在 Git 儲存庫根目錄開啟 PowerShell，先檢查環境。

```powershell
git status --short
py -3.14 --version
```

確認工作樹乾淨，且本次要打包的程式、圖示與建置設定已納入版控，再執行 `.\build_exe.bat`。腳本使用獨立的 `.venv314-rc2`，將已追蹤的檔案複製到新的建置目錄，依序比對鎖定版本、執行 `pip check`、單元測試及 `pip-audit --strict`。通過後使用 [QiaoCapture.spec](QiaoCapture.spec) 打包並收集授權文件。

### 核對建置結果

以最後一行 **Internal candidate only** 顯示的目錄為準。下表路徑相對於 `build/<版本>-<UTC時間>/`。專案根目錄的 `dist/` 保留舊版。

| 產物 | 用途 |
| --- | --- |
| `dist/QiaoCapture/QiaoCapture.exe` | 在完整資料夾內測試，保留相鄰的 `_internal/` |
| `dist/QiaoCapture-Windows-x64.zip` | 解壓到新資料夾進行實機驗收 |
| `dist/SHA256SUMS.txt` | 核對本次 ZIP 的 SHA-256 |
| `dist/manifest.json` | 查閱建置提交、環境、時間、來源及成品雜湊 |
| `audit.json` | 查閱本次 Python 套件稽核結果 |

建置完成後，依 [SBOM 索引](SBOM/README.md) 補做原生與內嵌元件盤點，再依 [發布檢查清單](RELEASE_CHECKLIST.md) 驗證實際成品及授權文件。

### 建置時常見問題

- **ZIP 壓縮時檔案被占用**　關閉占用程式後重新執行建置。既有 ZIP 及校驗檔不覆寫。
- **找不到圖示**　確認 `assets/app.ico` 已隨原始碼下載。若只有四張原始 PNG，先執行 `.\build_icon.bat`，再重新建置。
- **資安查核失敗**　2026.12.24.2 起由 Qt 直接儲存 PNG，已移除 Pillow 與掃描例外。嚴格稽核失敗會停止建置，請檢查網路連線或處理套件弱點。
- **套件版本不符**　確認三份 `requirements*.txt` 來自同一次提交。若出現 `locked=absent`，表示環境內有清單以外的套件，請檢查 `.venv314-rc2`。

## 版本管理與發布

提交前用 `git status --short` 確認程式、測試、圖示、建置設定、[版本紀錄](CHANGELOG.md) 和經審查的 [SBOM](SBOM/README.md) 齊全。手動補充的授權聲明放在 `THIRD_PARTY_LICENSES/` 根目錄。不要提交虛擬環境、成品、憑證或私人截圖，尤其留意 `assets/` 內的圖片。

[相依檢查](.github/workflows/security.yml) 定期執行測試及稽核。[Windows 建置](.github/workflows/build.yml) 在推送至 main 或手動觸發時執行完整建置。工作流程只上傳該次的建置清單、稽核報告與校驗值，保留 14 天。這些校驗值僅適用於該次建置。簽章與對外發布仍需另行審核。

### 版本更新通知

主畫面右上角的 **版本更新** 可查看目前版本。尚未設定官方公開儲存庫的版本會停用查詢。啟用來源後，可選「立即檢查更新」，或自行勾選啟動時檢查。自動檢查預設關閉，每 24 小時最多查詢一次，手動查詢不受此限。沒有網路時仍可截圖。

有新版時可閱讀更新說明、選「稍後提醒」等下次符合條件的啟動檢查，或勾選「略過此版本的自動提醒」。手動檢查仍可查看略過的版本。按「前往下載新版」才會開啟預設瀏覽器，程式不會自行下載、覆蓋或安裝。下載後用 `Get-FileHash .\QiaoCapture-Windows-x64.zip -Algorithm SHA256` 比對校驗值，解壓縮至新資料夾再啟動。

### 維護者如何發布新版

1. 在 [version.py](version.py) 核對 `GITHUB_OWNER`（僅帳號或組織名）及 `GITHUB_REPO`。**留空建置的舊版無法自行找到日後建立的儲存庫**，需手動取得首次設定好來源的版本。
2. 在同一檔案更新 `APP_VERSION`，同日修訂可加流水號，例如 `2026.12.24.3`。主視窗、版本比較及 Windows EXE 檔案內容共用此版本號。提交版本變更，確認工作樹乾淨後執行 `.\build_exe.bat` 並完成發布驗收。
3. 驗收通過後，以 `manifest.json` 記載的建置提交為目標，在 GitHub Releases 建立 **正式版**，標籤使用小寫 `v` 加完整版本號，例如 `v2026.12.24.3`。填寫更新說明、附上 ZIP 與 `SHA256SUMS.txt`，確認此版為 Latest。程式只查詢 [GitHub 最新正式版](https://docs.github.com/en/rest/releases/releases#get-the-latest-release)，不通知草稿或預發布版。
4. 使用者亦可在 GitHub 專案選擇 **Watch → Custom → Releases** 訂閱發布通知。

## 授權與商業使用

**本專案自有程式碼採 [MIT License](LICENSE)，允許商業使用、修改、再散布及銷售。** 維護者不收取自有程式碼授權費。複製或散布程式碼或其實質部分時，須保留著作權與授權聲明。另請核對[圖示使用說明](assets/ASSETS_LICENSE.md)及第三方元件各自的授權條款。

**要把 EXE 或 ZIP 提供給客戶或公開下載時**，無論是否收費，都需核對該版實際隨附的元件與授權。請保留完整的 `LICENSE.txt`、`NOTICE.txt` 及 `THIRD_PARTY_LICENSES/`，並履行各元件適用的原始碼提供等義務。詳見 [第三方聲明](NOTICE.md)。

### 發布版本的元件選擇

維護方向為保留 MIT 自有程式碼，優先採用可依 LGPLv3 散布的 Qt 元件。目前以 `PySide6-Essentials 6.12.1` 取代完整 PySide6，保留 QtCore、QtGui、QtWidgets、QtNetwork、QtSvg 及必要插件。本版成品可查閱 [原生元件清單](SBOM/rc3/native.csv) 與 [內嵌庫清單](SBOM/rc3/embedded.csv)。開發環境中的 OpenCV wheel 仍含 FFmpeg 影音外掛，建置時會精確排除。第三方元件的散布條件見 [授權核對表](THIRD_PARTY_LICENSES/REVIEW.md)。

## 隱私與安全設計

巧截圖以離線運作、本機處理與最小權限為設計原則：

- **離線使用**：不提供網路服務，也不開放對外 API；核心截圖功能無須網路。
- **選用更新查詢**：僅在已設定來源且使用者手動查詢或啟用自動檢查時，以 HTTPS 存取 `api.github.com`。GitHub 可見來源 IP 和請求資訊。檢查不傳送截圖、目前版本、裝置識別碼或檔案內容。偏好、查詢時間和略過版本保存在本機使用者設定。
- **不自動上傳**：不自動將截圖或操作資料傳送至外部服務。
- **一般使用者權限**：不要求 Windows 系統管理員權限。
- **本機處理**：螢幕擷取、拼接、預覽及 PNG 匯出在本機完成。
- **不自動載入外部內容**：不自動載入未知來源圖片、第三方外掛或執行外部程式。

上述為專案設計原則；公開發布前仍須驗證原始碼、打包內容與實際行為。**建置時安裝 Python 依賴需要網路**，與發布後的離線截圖功能不同。

請自行確認截圖不含個資、帳密或其他敏感內容再分享。原始碼儲存庫不應上傳 `.venv`、憑證、私人截圖或個人設定。依賴安全掃描與通報方式見 [資安政策](SECURITY.md)。

## 資安維護

**日常建置直接執行 `.\build_exe.bat`。** 建置會讀取既有鎖定清單，不會自動升級到最新版或覆寫清單。只有在審核套件更新時，才另外產生候選清單。

### 四份維護資料

| 檔案或目錄 | 用途 | 更新時機 |
| --- | --- | --- |
| [requirements-lock.txt](requirements-lock.txt) | 固定 Windows x64 建置環境的完整套件版本，含 pip、直接及間接依賴 | 套件變更通過審核後更新，與原始碼一同提交 |
| [SECURITY_UPDATE_REPORT.md](SECURITY_UPDATE_REPORT.md) | 記錄安全公告、受影響版本、實際呼叫路徑、更新前後版本、測試結果及待辦事項 | 發現漏洞、完成修補或確認發布狀態時追加紀錄 |
| [SBOM/](SBOM/) | 保存軟體物料清單，區分開發與建置工具、正式執行依賴、原生 DLL、內嵌函式庫及檔案 SHA-256 | 每次發布依實際 EXE 和 ZIP 重新盤點，按版本保存歷史快照 |
| [requirements-build.txt](requirements-build.txt) | 宣告 PyInstaller、pip-audit 等建置工具及必要的安全版本限制 | 建置工具或安全版本要求改變時更新。執行套件需求另見 [requirements.txt](requirements.txt) |

### 套件更新與驗收

1. **確認影響範圍。** 查閱上游公告，分開記錄本機安裝版本、已發布版本和修補目標。例如 `filelock` 由 `pip-audit → CacheControl[filecache] → filelock` 引入。它出現在建置清單中，不能單憑這點判定 EXE 已包含其程式碼。
2. **在隔離環境測試。** 需要時先調整直接依賴的版本限制。以下 PowerShell 範例用新的 `.venv-review` 從既有清單起步，以 `filelock 4.6.2` 示範指定版本。實際更新時替換為審核過的套件和版本，任一步失敗就停止。

   ```powershell
   py -3.14 -m venv .venv-review
   $py = '.\.venv-review\Scripts\python.exe'
   & $py -m pip install --only-binary=:all: -r requirements-lock.txt
   & $py -m pip install --only-binary=:all: -r requirements.txt -r requirements-build.txt 'filelock==4.6.2'
   & $py -m pip check
   & $py -m pip_audit --strict
   & $py -m unittest discover -s tests -v
   & $py -m pip freeze --all | Set-Content -Encoding ascii .venv-review\candidate.txt
   Compare-Object (Get-Content requirements-lock.txt) (Get-Content .venv-review\candidate.txt)
   ```

3. **審查差異再更新。** 確認候選清單每行均為 `套件名稱==版本`，包含 pip，沒有意外升降版、本機路徑或額外套件。確認後才執行以下命令。若版本完全相同，無須複製。

   ```powershell
   Copy-Item .venv-review\candidate.txt requirements-lock.txt
   git diff -- requirements-lock.txt requirements.txt requirements-build.txt
   .\.venv-review\Scripts\python.exe scripts\verify_lock.py
   ```

4. **記錄與發布。** 將查核日期、更新原因、掃描結果及是否已重包寫入資安報告。準備發布時，執行 `.\build_exe.bat`，依 [發布檢查清單](RELEASE_CHECKLIST.md) 測試實際成品、核對授權文件及更新 SBOM。現有 EXE 和 ZIP 不會隨本機套件更新而改變。

鎖定清單控制 Python 套件版本。若要重現同一發行環境，還需記錄 Python 修補版、Windows 架構及實際 wheel 的雜湊。相同套件版本無法保證 EXE 逐位元相同。`pip-audit` 的結果也不能取代 Qt、OpenCV、FFmpeg 等原生元件的公告複核。
