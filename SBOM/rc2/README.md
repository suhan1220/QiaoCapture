# 巧截圖 2026.12.24.2 內部候選版

此版移除 Pillow，解決 [CVE-2026-137940](https://github.com/python-pillow/Pillow/security/advisories/GHSA-rr9w-vmjp-9cg9) 在本版的相依風險。上游列出修補目標 13.1.0，查核時 PyPI 最新正式版仍為 13.0.0。保留 [前版紀錄](../stage3/README.md) 與前版環境，舊包不受本次變更影響。

## 變更及測試

建置提交 `d81111f741e5ca876461285e9781785bd931cca6`，輸出至 `build/2026.12.24.2-20261224T025056Z/dist/`。ZIP 共 81,411,267 bytes，SHA-256 為 `57d9ec37f2037f1f65a016c28b8fc47d288a274d665a46883426302b4683a9e7`。372 個檔案重新讀取及核對雜湊通過。EXE 入口位元碼與來源比對一致，PYZ 和 ZIP 未見 PIL。原生檔案由 130 降為 124，移除五個 PIL 擴充及 _elementtree.pyd。

PowerShell 外層記錄命令因將 unittest 的正常標準錯誤輸出視為錯誤而回傳 1。成品清單已生成，另行重跑單元測試和 security_check.bat 均回傳 0，並獨立驗證 ZIP。

- 使用既有 Qt QImage 的 BGR888 格式直接輸出 PNG，維持原始解析度及色彩。截圖、拼接、預覽及對話框操作不變。PNG 壓縮結果及中繼資料可能不同。
- 獨立 .venv314-rc2 找不到 PIL 模組，39 筆鎖定相符。pip check 與 pip-audit --strict 通過，未使用忽略清單或建置例外。[原始掃描](audit.json) 僅涵蓋當次可查的 Python 套件。
- 13 項原始碼測試通過。以 OpenCV 回讀程式寫出的合成 PNG，321 × 1510 中文檔名及另測 1 × 1、801 × 309、37 × 40000 非連續陣列，逐像素一致。寫入不存在目錄會顯示錯誤。
- [建置與逐檔雜湊](manifest.json)、[套件](python.csv)、[原生檔案](native.csv)、[內嵌庫](embedded.csv)。內嵌庫沿用前版相同容器雜湊的證據，未知版本仍待確認。

**暫不正式發布。** 本輪未重測完整 EXE 多螢幕、首次啟動與退出流程。CPython HTTP、pip 內建 urllib3、OpenCV 內嵌庫和 [第三方授權](../../THIRD_PARTY_LICENSES/REVIEW.md) 等事項持續列管。
