# 巧截圖資安政策

[v2026.12.24.3 的公開 ZIP](SBOM/README.md) 含未簽章的 EXE，仍有安全與授權待辦。請比對完整雜湊，並參閱 [Code signing policy](CODE_SIGNING.md) 和[隱私權政策](PRIVACY.md)。

## 私下通報

若官方 GitHub 儲存庫已啟用私人漏洞通報，請使用 Security 頁面的 Report a vulnerability。否則請透過已知的私人管道聯絡維護者。請提供版本號、ZIP SHA-256、Windows 版本、重現步驟及影響。請用合成圖片重現，避免在公開議題貼出敏感截圖、帳密或未遮蔽的紀錄。

## 維護範圍

巧截圖 V1 預覽版以 Windows 10／11 x64 為目標。自 v2026.12.24.2 起已移除 Pillow。原生元件、Python HTTP 處理與 pip 內建的 urllib3 仍需追蹤。請使用 ZIP 的完整 SHA-256 在 [SBOM 索引](SBOM/README.md) 查找該次建置，再查閱 [資安更新報告](SECURITY_UPDATE_REPORT.md)。舊版實測紀錄僅適用於當時的成品。

目前原始碼的更新來源為 [suhan1220/QiaoCapture](https://github.com/suhan1220/QiaoCapture/releases)。自動查詢預設關閉。舊版若未設定來源，請手動前往發布頁。取得新版後，先比對完整 ZIP 的 SHA-256，再解壓到新目錄。

## 相依檢查

- 建置環境就緒後，在專案根目錄執行 `scripts/security_check.bat`，用 `pip check` 及 `pip-audit` 檢查 `.venv314-rc2`。
- 儲存庫啟用 GitHub Actions 後，依賴檢查排定每日臺北時間 23 時執行。也可手動觸發，或在推送變更至 `requirements*.txt` 或 `.github/workflows/security.yml` 時執行。請在 Actions 查看結果，通知依 GitHub 設定而定。
- 掃描只反映當次可查到的 Python 套件公告。另須核對 Python 執行環境、原生 DLL、靜態連結庫及實際呼叫路徑。本機更新不會改變已交付的 EXE，修補後須重新建置、盤點和驗收。
