# 巧截圖版本紀錄

## v2026.12.24.3

- 設定更新來源為 `suhan1220/QiaoCapture`。自動檢查預設關閉，關閉主視窗時會取消尚未執行的啟動檢查。
- [公開下載](https://github.com/suhan1220/QiaoCapture/releases/tag/v2026.12.24.3) 的 ZIP 未包含後續等待時間箭頭修正。不同建置的校驗值見 [SBOM 索引](SBOM/README.md)。

## v2026.12.24.2 內部候選版

- 改用 Qt 直接儲存無損 PNG，移除 Pillow 及先前的稽核例外。截圖、拼接和預覽操作維持不變。
- 建置環境使用 `.venv314-rc2`。39 個套件與鎖定檔一致，當次嚴格稽核未報已知漏洞。13 項自動化測試通過，另測 40,000 像素高的 PNG，回讀結果逐像素一致。
- ZIP 共 372 個檔案，含 124 個原生檔案。乾淨 Windows 主機的完整 EXE 操作與授權審查仍待完成。詳見 [驗收紀錄](SBOM/rc2/README.md)。

## v2026.12.24.1 內部候選版

- 建置環境升至 CPython 3.14.11 x64，封裝的 OpenSSL、Expat 和 Zstandard 分別更新至 3.5.10、2.11.0 和 1.6.0。
- 每次建置使用獨立目錄，保存 Git 提交、來源及成品雜湊。加強 PyInstaller 收集清單及 ZIP 檢查。
- 當次稽核回報 Pillow 的 CVE-2026-137940。解壓後首次啟動遭拒絕存取，重試看到主視窗，正常退出仍待確認。詳見 [驗收紀錄](SBOM/stage3/README.md)。

## v2026.12.18 精簡候選版（尚未公開發布）

本次記錄對應 ZIP SHA-256 `92b4ba3274258b60608fe84f193657d708d95353c53852e3979102a1437420ca`。

### 操作

- 長截圖開始前提示 Esc 的用途。擷取中按 Esc 或點選「完成並預覽」會嘗試補抓最後一段，再顯示拼接結果。
- 保留框選、單張截圖、手動長截圖、預覽及 PNG 儲存。官方更新來源尚未設定，版本查詢停用。

### 封裝與相依

- 建置改用獨立的 `.venv314-release`，採用 PySide6-Essentials 與 shiboken6 6.12.1。建置環境鎖定 filelock 4.6.2 和 urllib3 2.8.1。
- 保留 Qt 核心介面元件、cv2.pyd 及 NumPy。ZIP 未含 Qt Virtual Keyboard、Multimedia、WebEngine 或 OpenCV FFmpeg 影音外掛。本機 OpenCV wheel 仍有該外掛。
- ZIP 共 339 個檔案，含 130 個原生檔案，比舊版少 11 個原生檔案。詳見 [本版 SBOM](SBOM/v2026.12.18-92b4ba327425/README.md)。

### 驗收

12 項自動化測試通過，一般環境解壓啟動成功。2026/12/18 使用者回報整體實測通過。乾淨主機、首次啟動異常、完整操作與網路流量、原生元件風險及授權仍待複核。詳見 [發布檢查清單](RELEASE_CHECKLIST.md) 與 [資安更新報告](SECURITY_UPDATE_REPORT.md)。
