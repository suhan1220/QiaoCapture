# 巧截圖（QiaoCapture）使用及再散布聲明

Copyright (c) 2026 suhan.tw

巧截圖自有程式碼採 MIT 授權，允許商業使用、修改、再散布與銷售。複製或散布自有程式碼或其實質部分時，請保留著作權與授權聲明。完整條款與免責聲明見原始碼中的 LICENSE 或發布包中的 LICENSE.txt。

## 應用程式圖示

維護者與 ChatGPT 討論設計構想，透過 ChatGPT 生成圖示並選定使用。原始碼儲存庫的 assets/ASSETS_LICENSE.md 記錄圖示來源與封裝方式。目前未另行指定圖示的授權條款。若要單獨取用、修改或隨軟體再散布圖示，請先確認適用的使用條件。

## 第三方元件

Python、PySide6、Qt、shiboken6、mss、OpenCV、NumPy、PyInstaller 啟動器及其他隨附元件依各自授權提供。OpenCV 外掛可能內嵌 FFmpeg 及其他函式庫。再散布完整軟體時請核對該版實際檔案及 THIRD_PARTY_LICENSES 內的聲明。建置工具也可能列於 requirements-lock.txt，清單中的套件不一定隨程式執行。

本程式使用 Qt。對依 LGPLv3 提供的函式庫，使用者可依該授權修改、以介面相容的版本替換、執行重新連結的程式，並為偵錯此類修改進行逆向工程。再散布者須依適用條款保留聲明、提供 LGPLv3 和 GPLv3 全文、對應原始碼的取得方式及必要安裝資訊。不同 Qt 模組可能有不同條款，例如 Qt Virtual Keyboard 採 GPLv3 或商業授權。

Qt 授權資訊 https://doc.qt.io/qt-6/licensing.html
Qt Virtual Keyboard https://doc.qt.io/qt-6/qtvirtualkeyboard-index.html

## 隱私

截圖及拼接在本機處理。若版本已設定官方更新來源，手動查詢或自行啟用自動檢查時會連線 GitHub，對方可見來源 IP。更新查詢不傳送截圖。分享畫面前請確認沒有敏感資訊。
