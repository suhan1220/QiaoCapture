# 巧截圖軟體物料清單（SBOM）

> **歷史建置說明**　本儲存庫從專案快照開始。v2026.12.24.2 及更早候選版的 Git 提交編號屬於整理前的開發歷史，無法在此儲存庫直接查出。原始驗收紀錄與雜湊保留供核對舊成品。v2026.12.24.3 的建置提交可在本儲存庫查核。

## 選擇對應的建置紀錄

2026-12-24 核對 [v2026.12.24.3 公開附件](https://github.com/suhan1220/QiaoCapture/releases/tag/v2026.12.24.3) 的 ZIP 雜湊與 [05:41 UTC 建置](rc3/README.md) 相符，來源提交為 `58ff082`。原驗收紀錄保留建置當時的內部狀態。公開上架不代表待辦的實機、資安及授權審查已完成。

同版號的標籤指向 `309a9dd`。該提交的 06:13 UTC 本機建置含箭頭修正，ZIP SHA-256 為 `0f54d8ce320fc10c6eae23619edbe04a77f3c685b12fe6371c7fde82196feccd`，尚未上架。請勿將此值用於驗證既有公開附件。

請在要驗證的 ZIP 所在目錄執行下列指令，將結果與對應紀錄中的完整 SHA-256 比對。表中前 12 碼只供快速查找。新成品位於 `build/<版本>-<UTC時間>/dist/`，根目錄的 `dist/` 保留 12/18 精簡版。

```powershell
Get-FileHash -LiteralPath .\QiaoCapture-Windows-x64.zip -Algorithm SHA256
```

| 版本與驗收紀錄 | ZIP SHA-256 前 12 碼 | 建置差異 |
| --- | --- | --- |
| [2026.12.24.3](rc3/README.md) | `132e45c8cee6` | 設定 GitHub 更新來源，見 [完整清單](rc3/manifest.json) 和 [校驗值](rc3/SHA256SUMS.txt) |
| [2026.12.24.2](rc2/README.md) | `57d9ec37f203` | Qt 儲存 PNG，移除 Pillow，見 [完整清單](rc2/manifest.json) |
| [2026.12.24.1](stage3/README.md) | `561793482e06` | CPython 3.14.11，見 [完整清單](stage3/manifest.json) |
| [2026.12.18 精簡版](v2026.12.18-92b4ba327425/README.md) | `92b4ba327425` | Qt Essentials，排除 OpenCV FFmpeg 外掛 |

## v2026.12.24.2 內部候選版

[Python 套件](rc2/python.csv) · [原生檔案](rc2/native.csv) · [內嵌庫](rc2/embedded.csv) · [套件稽核](rc2/audit.json)

## v2026.12.18 精簡候選版

ZIP SHA-256 為 `92b4ba3274258b60608fe84f193657d708d95353c53852e3979102a1437420ca`。使用者回報整體實測通過，發布前待辦事項見 [驗收紀錄](v2026.12.18-92b4ba327425/README.md)。

| 清單 | 查核範圍 |
| --- | --- |
| [Python 套件](v2026.12.18-92b4ba327425/python.csv) | 40 個套件，含直接與間接依賴、建置及開發用途 |
| [原生檔案](v2026.12.18-92b4ba327425/native.csv) | 345 筆，隨附 130 筆，僅環境中存在 215 筆 |
| [內嵌函式庫](v2026.12.18-92b4ba327425/embedded.csv) | 32 筆，隨附 24 筆。雜湊屬於承載該庫的檔案 |
| [ZIP 逐檔清單](v2026.12.18-92b4ba327425/zip-files.csv) | 339 個檔案的路徑、大小、SHA-256 及比對結果 |

## 歷史快照

本層的 [python.csv](python.csv)、[native.csv](native.csv)、[embedded.csv](embedded.csv)、[zip-files.csv](zip-files.csv) 和 [filelock.csv](filelock.csv) 保留精簡前的盤點及個別套件紀錄。歷史背景見 [資安更新報告](../SECURITY_UPDATE_REPORT.md)。

## 重建後如何留存

1. 在本次建置目錄保存 `audit.json` 和 `dist/manifest.json`。核對清單中的 Git 提交、原始碼、鎖定檔、EXE、ZIP 及逐檔雜湊，並比對 `dist/SHA256SUMS.txt`。
2. 為新成品建立獨立快照目錄，記錄版本號和完整 ZIP 雜湊。用安裝紀錄、PyInstaller 收集清單、原生檔案相依及實際 ZIP 交叉核對，另行產生套件、原生及內嵌庫清單。無法確認的版本或授權須註明。
3. 保存驗收證據與未決事項，更新本索引及 [發布檢查清單](../RELEASE_CHECKLIST.md)。若另行壓縮 SBOM 文件，請單獨記錄該壓縮檔的雜湊。
