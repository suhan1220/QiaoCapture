# 巧截圖 v2026.12.24.3（Windows x64）

巧截圖支援單張截圖與手動捲動長截圖。擷取和拼接都在本機完成，無須登入。

## 本版重點

- 沿用 Qt 直接儲存無損 PNG，無須 Pillow，保留原始解析度與色彩。
- 在「版本更新」可手動查詢 GitHub 正式版，也可開啟啟動時檢查。自動檢查預設關閉，程式不會自行下載或安裝。

## 檔案驗證

本版 EXE 未加上數位簽章。適用於 Windows 10／11 x64。

本頁校驗值對應建置提交 `58ff082`。標籤 `309a9dd` 的等待時間箭頭修正尚未包含在此 ZIP。

[Code signing policy](https://github.com/suhan1220/QiaoCapture/blob/main/CODE_SIGNING.md) · [Privacy policy](https://github.com/suhan1220/QiaoCapture/blob/main/PRIVACY.md)

```text
132e45c8cee69d59b5d1924299cdf3f4b95582238ed000cf2ce6d97656d2c734  QiaoCapture-Windows-x64.zip
```

## 下載與使用

1. 請下載 `QiaoCapture-Windows-x64.zip` 和 `SHA256SUMS.txt`。GitHub 的 Source code 壓縮檔只含原始碼。
2. 在下載目錄開啟 PowerShell，執行 `Get-FileHash .\QiaoCapture-Windows-x64.zip -Algorithm SHA256`，比對校驗檔中的完整雜湊。若不一致，請勿執行。
3. 將整個 ZIP 解壓到新資料夾，保留 `_internal`，執行 `QiaoCapture\QiaoCapture.exe`。
4. 選取截圖區域，開始長截圖後緩慢捲動，每次保留部分重疊畫面。停止捲動後按 Esc，檢查預覽再儲存 PNG。

固定工具列、重複內容或快速捲動可能造成接縫錯位或遺漏。舊版若無法查詢更新，請直接前往 [GitHub Releases](https://github.com/suhan1220/QiaoCapture/releases) 下載。
