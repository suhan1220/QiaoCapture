# 巧截圖 QiaoCapture 維護指南

適用於整個儲存庫。以繁體中文說明變更、測試結果與未確認事項。目標平台為 Windows 10／11 x64，以下指令從專案根目錄的 PowerShell 執行。

## 開始工作

1. 執行 `git status --short`、`git log -1 --oneline`，檢查相關檔案的差異。保留使用者未提交的修改，接續已有實作。
2. 先讀 [README](README.md)。涉及資安或發布時，另讀 [資安政策](SECURITY.md)、[更新報告](SECURITY_UPDATE_REPORT.md)、[SBOM 索引](SBOM/README.md) 和 [發布檢查清單](RELEASE_CHECKLIST.md)。用 ZIP 的完整 SHA-256 找對應紀錄，同版號可能有多次建置。
3. 區分工作區原始碼、候選版與已交付成品。保留舊 EXE、ZIP、雜湊、SBOM 和虛擬環境。先檢查 `build/` 的內容，這裡也可能存有候選版或虛擬環境使用的 Python。

## 修改程式

- `main.py` 負責框選、擷取、Esc 熱鍵、捲動拼接、預覽及 PNG 儲存。除非任務要求，維持操作、UI、原始解析度與色彩。用合成圖片測試，避免提交私人截圖、憑證或含敏感資訊的紀錄。
- PNG 由 Qt `QImage.Format_BGR888` 寫出。修改時注意 BGR 通道、每列位元組數、陣列記憶體壽命和寫入失敗回傳值。維持無 Pillow 的建置，避免重新引入非必要的影像或影音依賴。
- `updates.py` 處理更新查詢，`version.py` 管理版本與來源。官方帳號未設定時保持離線，測試使用模擬回應。區分版本時同步檢查 `scripts/build_version.py` 與更新版本解析。

## 開發與驗證

`run.bat` 用於開發，會在 `.venv314-release` 安裝執行依賴。候選建置與資安檢查另用 `.venv314-rc2`。以下指令適用於已備妥的候選環境。環境名稱或 Python 版本若有調整，依當次腳本同步更新本節。

```powershell
$python = '.\.venv314-rc2\Scripts\python.exe'
& $python -B -m unittest discover -s tests -v
& $python scripts/verify_lock.py
.\scripts\security_check.bat
```

- 依變更範圍選擇檢查。純文件修改核對路徑、連結與指令即可。程式修改執行相關測試，建置前跑完整測試。逐項查看退出碼，記錄失敗原因和未執行項目。
- 擷取或拼接變更須涵蓋框選取消、Esc、重複內容、末段與失敗時保留畫面。PNG 變更用獨立解碼器逐像素比對，涵蓋奇數寬度、長圖、中文路徑及寫入失敗。
- `security_check.bat` 執行 `pip check` 與 `pip-audit --strict`。線上查詢失敗要列為未完成。不要停用 TLS 驗證、修改 `pip._vendor` 或忽略漏洞來通過建置。

## 相依與安全更新

- 分開維護 `requirements.txt`、`requirements-build.txt` 和 `requirements-lock.txt`。在獨立環境驗證相容 wheel 及完整鎖定清單，避免將開發環境的額外套件寫入鎖定檔。
- 更新 Python 時核對官方 Windows x64 版本，同步檢查 `build_exe.bat`、`scripts/candidate.py`、`.github/workflows/security.yml` 與測試環境。不要手動換掉內建 DLL。
- 查核 CVE 時記錄日期、官方來源、版本範圍、觸發條件與實際封裝證據。分開判斷獨立套件、pip 內建副本、原生 DLL、靜態庫和稽核工具。無法查證就標記待確認，移除元件與上游修補要分開記錄。

## 建置與發布

1. 確認 `version.py` 的候選編號和 Git 工作樹。建置腳本要求乾淨的工作樹，只複製已追蹤檔案。不要為通過檢查而提交或丟棄他人的修改。
2. 執行 `.\build_exe.bat`。目前要求 CPython 3.14.11 x64，透過 `scripts/candidate.py` 使用受版控的 `QiaoCapture.spec`。保留對 OpenCV FFmpeg 外掛的精確比對及 Qt 精簡規則。外掛改名時重新盤點，保留 cv2、NumPy 和必要的 Qt 平台插件。
3. 以最後輸出的 `build/<版本>-<UTC時間>/dist/` 為準。根目錄 `dist/` 留存歷史成品。核對 `manifest.json`、`SHA256SUMS.txt`、上層 `audit.json` 及實際 EXE、ZIP 雜湊。檢查 TOC、PYZ、原生匯入、ZIP 和執行期模組，為新建置另存 SBOM 與驗收紀錄。
4. 在未安裝 Python 的乾淨 Windows 主機解壓測試，確認首次啟動、正常退出、不同 DPI、多螢幕、實體 Esc、拼接及 PNG 回讀。原始碼測試與舊版實測結果分開記錄。
5. 依 [第三方授權核對表](THIRD_PARTY_LICENSES/REVIEW.md) 查核隨附聲明、Qt 對應來源與替換方式、Microsoft Runtime 和靜態庫。授權收集完成不代表已取得散布權。安全、授權或必要驗收尚未完成時保持內部候選狀態，未經授權不對外發布。
