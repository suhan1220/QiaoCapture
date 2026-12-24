"""QiaoCapture V1 - manual scrolling, Windows-oriented desktop app."""
import ctypes
from ctypes import wintypes
import os
import sys
import time
from pathlib import Path

import cv2
import mss
import numpy as np
from PySide6.QtCore import Qt, QRect, QTimer, Signal, QObject
from PySide6.QtGui import QImage, QPixmap, QPainter, QColor, QPen, QKeySequence, QShortcut, QIcon
from PySide6.QtWidgets import (QApplication, QWidget, QMainWindow, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QMessageBox, QScrollArea, QCheckBox, QSpinBox,
    QStyle, QStyleOptionSpinBox)

from updates import UpdateDialog
from version import APP_NAME, APP_VERSION


STYLE = """
QWidget#surface {
    background: #F5F7FA; color: #1E293B;
    font-family: "Microsoft JhengHei UI"; font-size: 14px;
}
QLabel, QCheckBox, QPushButton, QSpinBox {
    color: #1E293B; font-family: "Microsoft JhengHei UI"; font-size: 14px;
}
QLabel#title { font-size: 23px; font-weight: bold; }
QLabel#heading { font-weight: bold; font-size: 16px; }
QLabel#muted { color: #52647C; font-size: 13px; }
QWidget#card { background: white; border: 1px solid #E0E6EF; border-radius: 12px; }
QPushButton {
    background: white; border: 1px solid #CBD5E1; border-radius: 8px;
    padding: 8px 14px; font-weight: bold;
}
QPushButton:hover { background: #EFF6FF; }
QPushButton#area { background: #F1F6FF; border: 1px dashed #81A9F9; color: #1D4ED8; }
QPushButton#area:hover { background: #E0ECFF; }
QPushButton#primary { background: #2563EB; border-color: #2563EB; color: white; }
QPushButton#primary:hover { background: #1D4ED8; }
QPushButton#finish { background: #FF6B6B; color: #301017; border-color: #FF6B6B; }
QPushButton#finish:hover { background: #EF5350; }
QCheckBox:disabled { color: #64748B; }
QPushButton#primary:disabled, QPushButton#area:disabled {
    background: #E9EEF5; color: #64748B; border-color: #E2E8F0;
}
QPushButton:focus, QPushButton#area:focus, QPushButton#primary:focus,
QPushButton#finish:focus { border: 2px solid #193557; }
QSpinBox { background: white; border: 1px solid #CBD5E1; border-radius: 6px; padding: 6px; }
QSpinBox::up-button, QSpinBox::down-button {
    subcontrol-origin: border; width: 24px; background: #EFF6FF; border-left: 1px solid #CBD5E1;
}
QSpinBox::up-button { subcontrol-position: top right; border-top-right-radius: 6px; }
QSpinBox::down-button { subcontrol-position: bottom right; border-bottom-right-radius: 6px; }
QSpinBox::up-button:hover, QSpinBox::down-button:hover { background: #DBEAFE; }
QSpinBox::up-button:pressed, QSpinBox::down-button:pressed { background: #BFDBFE; }
QSpinBox::up-arrow, QSpinBox::down-arrow { image: none; }
QCheckBox { spacing: 9px; }
QLabel#notice { padding: 10px; border-radius: 8px; }
QLabel#notice[state="idle"] { background: #E8EFFB; color: #284E91; }
QLabel#notice[state="active"], QLabel#notice[state="done"] {
    background: #FFE4E2; color: #952F36; font-weight: bold;
}
QLabel#notice[state="warning"] {
    background: #FFF1F0; color: #C24141; border: 1px solid #FFB3AD;
}
QScrollArea { border: 1px solid #DDE4ED; background: #E6EBF2; }
"""


def notice(label, state, text):
    symbol = {'idle': 'ⓘ', 'active': '●', 'done': '✓', 'warning': '⚠'}[state]
    label.setObjectName('notice')
    label.setProperty('state', state)
    label.setText(f'<span style="font-family: Segoe UI Symbol">{symbol}</span>&nbsp; {text}')
    label.style().unpolish(label)
    label.style().polish(label)
    label.update()


def card(parent, title):
    panel = QWidget(objectName='card')
    layout = QVBoxLayout(panel)
    layout.setContentsMargins(18, 16, 18, 16)
    layout.setSpacing(12)
    layout.addWidget(QLabel(title, objectName='heading'))
    parent.addWidget(panel)
    return layout


def enable_dpi():
    if sys.platform == 'win32':
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(2)
        except Exception:
            try:
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass


def to_pixmap(arr):
    rgb = cv2.cvtColor(arr, cv2.COLOR_BGR2RGB)
    h, w = rgb.shape[:2]
    return QPixmap.fromImage(QImage(rgb.data, w, h, w * 3, QImage.Format.Format_RGB888).copy())


class SelectionOverlay(QWidget):
    selected = Signal(object)
    cancelled = Signal()
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setCursor(Qt.CursorShape.CrossCursor)
        self.begin = None
        self.end = None
        # Virtual desktop geometry: supports negative coordinates on secondary monitors.
        screens = QApplication.screens()
        geo = screens[0].geometry()
        for s in screens[1:]:
            geo = geo.united(s.geometry())
        self.setGeometry(geo)

    def mousePressEvent(self, e):
        if e.button() == Qt.MouseButton.LeftButton:
            self.begin = e.position().toPoint()
            self.end = self.begin
            self.update()

    def mouseMoveEvent(self, e):
        if self.begin is not None:
            self.end = e.position().toPoint()
            self.update()

    def mouseReleaseEvent(self, e):
        if self.begin is None:
            return
        self.end = e.position().toPoint()
        r = QRect(self.begin, self.end).normalized()
        self.hide()
        if r.width() >= 40 and r.height() >= 40:
            self.selected.emit((r.x() + self.geometry().x(), r.y() + self.geometry().y(), r.width(), r.height()))
        else:
            self.cancelled.emit()
        self.deleteLater()

    def keyPressEvent(self, e):
        if e.key() == Qt.Key.Key_Escape:
            self.cancelled.emit()
            self.close()

    def paintEvent(self, e):
        p = QPainter(self)
        p.fillRect(self.rect(), QColor(15, 23, 42, 85))
        if self.begin is not None and self.end is not None:
            r = QRect(self.begin, self.end).normalized()
            p.setCompositionMode(QPainter.CompositionMode.CompositionMode_Clear)
            p.fillRect(r, Qt.GlobalColor.transparent)
            p.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)
            p.setPen(QPen(QColor('#2563EB'), 2))
            p.drawRect(r)


class Stitcher:
    """Match vertical displacement via template matching on non-fixed interior strips."""
    def __init__(self, first, fixed=True):
        self.frames = [first]
        self.fixed = fixed
        self.overlaps = []
        self.rejected = 0
        self.last_confidence = 1.0

    @staticmethod
    def similarity(a, b):
        gray_a = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)
        gray_b = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
        return float(np.mean(cv2.absdiff(gray_a, gray_b)))

    def add(self, frame, *, moving=False):
        prev = self.frames[-1]
        h, w = prev.shape[:2]
        if frame.shape != prev.shape:
            return '尺寸不一致，已略過'
        if np.array_equal(prev, frame):
            return '畫面未變化'
        # Restrict matching to central 80% horizontally to avoid fixed sidebars/scrollbars.
        x1, x2 = int(w * .10), int(w * .90)
        # Reduce search cost without rounding vertical offsets.
        a = cv2.cvtColor(prev[:, x1:x2], cv2.COLOR_BGR2GRAY)
        b = cv2.cvtColor(frame[:, x1:x2], cv2.COLOR_BGR2GRAY)
        if a.shape[1] > 480:
            a = cv2.resize(a, (480, h), interpolation=cv2.INTER_AREA)
            b = cv2.resize(b, (480, h), interpolation=cv2.INTER_AREA)
        a = cv2.GaussianBlur(a, (3, 3), 0)
        b = cv2.GaussianBlur(b, (3, 3), 0)
        # Longer strips include row text as well as repeating table borders.
        sample_y = [int(h * ratio) for ratio in (.02, .12, .26, .43)]
        candidates = []
        stationary = 0
        for y in sample_y:
            strip_h = max(12, h // 6)
            if y + strip_h >= h:
                continue
            templ = b[y:y+strip_h, :]
            # Include zero to identify stationary strips and short final scrolls.
            search = a[y:, :]
            if search.shape[0] < strip_h:
                continue
            if np.std(templ) < 4:
                continue
            result = cv2.matchTemplate(search, templ, cv2.TM_CCOEFF_NORMED)
            _, score, _, loc = cv2.minMaxLoc(result)
            shift = loc[1]
            if score >= .82 and shift > 0:
                candidates.append((shift, score))
            elif score >= .99 and shift == 0:
                stationary += 1
        groups = [[c for c in candidates if abs(c[0] - dy) <= 2] for dy, _ in candidates]
        consistent = max(groups, key=lambda g: (len(g), sum(c[1] for c in g)), default=[])
        if len(consistent) < 2:
            if stationary >= 2 and not candidates:
                return '畫面未變化'
            if moving:
                return
            self.rejected += 1
            return '無法可靠比對，請縮小捲動距離後重試'
        shift = int(np.median([c[0] for c in consistent]))
        score = float(np.mean([c[1] for c in consistent]))
        if moving and (shift < h * .15 or score < .92):
            return
        self.frames.append(frame)
        self.overlaps.append(h - shift)
        self.last_confidence = score
        return f'已收錄第 {len(self.frames)} 張（位移 {shift}px，信心 {score:.2f}）'

    def compose(self):
        # Fixed headers/footers are naturally removed from subsequent frames because
        # only the new bottom strip is appended. This is heuristic, not semantic detection.
        parts = [self.frames[0]]
        for frame, overlap in zip(self.frames[1:], self.overlaps):
            parts.append(frame[overlap:, :, :])
        return np.concatenate(parts, axis=0)


class Preview(QMainWindow):
    def __init__(self, image):
        super().__init__()
        self.image = image
        self.setWindowTitle('長截圖預覽')
        self.resize(850, 700)
        base = QWidget(objectName='surface')
        base.setStyleSheet(STYLE)
        layout = QVBoxLayout(base)
        bar = QHBoxLayout()
        self.result = QLabel()
        notice(self.result, 'done', '拼接完成')
        bar.addWidget(self.result)
        save = QPushButton('儲存 PNG', objectName='primary')
        save.clicked.connect(self.save)
        bar.addWidget(QLabel(f'{image.shape[1]} × {image.shape[0]} px'))
        bar.addStretch()
        bar.addWidget(save)
        layout.addLayout(bar)
        scroll = QScrollArea()
        label = QLabel()
        label.setPixmap(to_pixmap(image))
        scroll.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        scroll.setWidget(label)
        scroll.setWidgetResizable(False)
        layout.addWidget(scroll)
        self.setCentralWidget(base)

    def save(self):
        path, _ = QFileDialog.getSaveFileName(self, '儲存長截圖', str(Path.home() / 'Pictures' / 'long_capture.png'), 'PNG (*.png)')
        if not path:
            return
        try:
            pixels = np.ascontiguousarray(self.image)
            height, width = pixels.shape[:2]
            image = QImage(pixels.data, width, height, pixels.strides[0], QImage.Format.Format_BGR888)
            if not image.save(path, 'PNG'):
                raise OSError(f'無法寫入 PNG 檔案：{path}')
            notice(self.result, 'done', '已儲存 PNG')
            self.result.setToolTip(path)
        except Exception as exc:
            notice(self.result, 'warning', '儲存失敗')
            self.result.setToolTip(str(exc))
            QMessageBox.critical(self, '儲存失敗', str(exc))


class DelaySpinBox(QSpinBox):
    def paintEvent(self, event):
        super().paintEvent(event)
        # Draw in Qt's actual button hit areas, independent of theme icons.
        option = QStyleOptionSpinBox()
        self.initStyleOption(option)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        for control, step, direction in (
            (QStyle.SC_SpinBoxUp, self.StepEnabledFlag.StepUpEnabled, -1),
            (QStyle.SC_SpinBoxDown, self.StepEnabledFlag.StepDownEnabled, 1),
        ):
            rect = self.style().subControlRect(QStyle.CC_SpinBox, option, control, self)
            enabled = self.isEnabled() and option.stepEnabled & step
            painter.setPen(QPen(QColor('#1D4ED8' if enabled else '#94A3B8'), 2))
            x, y = rect.center().toTuple()
            painter.drawLine(x - 4, y - 2 * direction, x, y + 2 * direction)
            painter.drawLine(x, y + 2 * direction, x + 4, y - 2 * direction)


class MainWindow(QMainWindow):
    ESC_ID = 0x5143
    WM_HOTKEY = 0x0312
    MOD_NOREPEAT = 0x4000
    VK_ESCAPE = 0x1B

    def __init__(self):
        super().__init__()
        self.setWindowTitle(f'{APP_NAME} v{APP_VERSION} - 手動模式')
        self.resize(480, 520)
        self.region = None
        self.esc_window = None
        self.finish_on_first_frame = False
        self.capture_delay = QTimer(self)
        self.capture_delay.setSingleShot(True)
        self.capture_delay.timeout.connect(self.begin_capture)
        QApplication.instance().aboutToQuit.connect(self.release_escape)
        self.stitcher = None
        self.last_change = 0
        self.last_observed = None
        self.preview = None
        self.timer = QTimer(self)
        self.timer.setInterval(150)
        self.timer.timeout.connect(self.sample)
        base = QWidget(objectName='surface')
        base.setStyleSheet(STYLE)
        layout = QVBoxLayout(base)
        layout.setContentsMargins(22, 20, 22, 20)
        layout.setSpacing(14)
        header = QHBoxLayout()
        logo = QLabel()
        logo.setPixmap(self.windowIcon().pixmap(40, 40))
        header.addWidget(logo)
        header.addWidget(QLabel(APP_NAME, objectName='title'))
        header.addStretch()
        self.updates = UpdateDialog(self)
        self.updates.setObjectName('surface')
        self.updates.setStyleSheet(STYLE)
        self.update_button = QPushButton('版本更新')
        self.update_button.clicked.connect(self.updates.open)
        header.addWidget(self.update_button)
        layout.addLayout(header)

        area = card(layout, '截圖區域')
        self.choose = QPushButton('＋   選取截圖區域', objectName='area')
        self.choose.setMinimumHeight(76)
        self.choose.clicked.connect(self.select_region)
        area.addWidget(self.choose)
        self.info = QLabel('框選可捲動的內容，避開固定工具列。', objectName='muted')
        area.addWidget(self.info)

        settings = card(layout, '拼接設定')
        self.fixed = QCheckBox('智慧排除重複區塊')
        self.fixed.setChecked(True)
        self.fixed.setToolTip('拼接時只保留新出現的畫面區段；不保證辨識所有固定元素')
        settings.addWidget(self.fixed)
        row = QHBoxLayout()
        row.addWidget(QLabel('畫面穩定等待時間'))
        row.addStretch()
        self.delay = DelaySpinBox()
        self.delay.setAccessibleName('畫面穩定等待時間')
        self.delay.setRange(300, 2000)
        self.delay.setValue(650)
        self.delay.setSingleStep(100)
        self.delay.setSuffix(' ms')
        row.addWidget(self.delay)
        settings.addLayout(row)
        layout.addStretch()
        self.status = QLabel()
        self.status.setWordWrap(True)
        notice(self.status, 'idle', '請先選取截圖區域')
        layout.addWidget(self.status)
        self.start = QPushButton('開始長截圖', objectName='primary')
        self.start.setEnabled(False)
        self.start.clicked.connect(self.begin)
        self.finish = QPushButton('完成並預覽', objectName='finish')
        check = QPixmap(36, 36)
        check.fill(Qt.GlobalColor.transparent)
        with QPainter(check) as painter:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setPen(QPen(QColor('#301017'), 4))
            painter.drawLine(5, 18, 14, 27)
            painter.drawLine(14, 27, 31, 8)
        self.finish.setIcon(QIcon(check))
        self.finish.clicked.connect(self.end)
        self.finish.hide()
        for button in (self.start, self.finish):
            button.setMinimumHeight(46)
            layout.addWidget(button)
        self.setCentralWidget(base)
        QShortcut(QKeySequence('Ctrl+Shift+F'), self, activated=self.end)
        QApplication.instance().focusWindowChanged.connect(self.updates.show_reminder)
        self.startup_check = QTimer(self)
        self.startup_check.setSingleShot(True)
        self.startup_check.timeout.connect(self.updates.check)
        if self.updates.auto.isChecked():
            self.startup_check.start(0)

    def set_capturing(self, active):
        self.update_button.setEnabled(not active)
        self.choose.setEnabled(not active)
        self.fixed.setEnabled(not active)
        self.delay.setEnabled(not active)
        self.start.setVisible(not active)
        self.finish.setVisible(active)

    def select_region(self):
        self.hide()
        QTimer.singleShot(350, self.show_overlay)

    def show_overlay(self):
        self.overlay = SelectionOverlay()
        self.overlay.selected.connect(self.set_region)
        self.overlay.cancelled.connect(self.show)
        self.overlay.show()

    def set_region(self, region):
        self.region = region
        self.choose.setText(f'{region[2]} × {region[3]} px\n重新選取區域')
        self.info.setText(f'左上角位置   X {region[0]}    Y {region[1]}')
        self.start.setEnabled(True)
        notice(self.status, 'idle', '開始後請緩慢向下捲動，按 Esc 完成並預覽。')
        self.show()
        self.raise_()

    def grab(self):
        x, y, w, h = self.region
        with mss.mss() as sct:
            shot = np.asarray(sct.grab({'left': x, 'top': y, 'width': w, 'height': h}))
        return cv2.cvtColor(shot, cv2.COLOR_BGRA2BGR)

    def register_escape(self):
        if sys.platform != 'win32':
            return False
        hwnd = wintypes.HWND(int(self.winId()))
        if not ctypes.windll.user32.RegisterHotKey(
                hwnd, self.ESC_ID, self.MOD_NOREPEAT, self.VK_ESCAPE):
            return False
        self.esc_window = hwnd
        return True

    def release_escape(self):
        if self.esc_window is not None:
            ctypes.windll.user32.UnregisterHotKey(self.esc_window, self.ESC_ID)
            self.esc_window = None

    def nativeEvent(self, event_type, message):
        if self.esc_window is not None:
            msg = wintypes.MSG.from_address(int(message))
            if msg.message == self.WM_HOTKEY and msg.wParam == self.ESC_ID:
                if self.capture_delay.isActive():
                    # Wait for the hidden window to clear before grabbing frame one.
                    self.finish_on_first_frame = True
                else:
                    QTimer.singleShot(0, self.end)
                return True, 0
        return super().nativeEvent(event_type, message)

    def closeEvent(self, event):
        self.startup_check.stop()
        self.updates.abort()
        self.capture_delay.stop()
        self.timer.stop()
        self.release_escape()
        super().closeEvent(event)

    def begin(self):
        if not self.region:
            QMessageBox.warning(self, '請先選取', '請先選取捲動內容區域。')
            return
        reminder = QMessageBox(self)
        reminder.setWindowTitle('長截圖操作提示')
        reminder.setText('<b>擷取中按 Esc 即可完成截圖並預覽</b>')
        reminder.setInformativeText(
            '開始後請緩慢向下捲動。即使巧截圖已最小化，按 Esc 也會保留已擷取的畫面。')
        reminder.setStandardButtons(QMessageBox.StandardButton.Ok | QMessageBox.StandardButton.Cancel)
        reminder.button(QMessageBox.StandardButton.Ok).setText('開始擷取')
        reminder.button(QMessageBox.StandardButton.Cancel).setText('返回')
        reminder.setDefaultButton(QMessageBox.StandardButton.Ok)
        if reminder.exec() != QMessageBox.StandardButton.Ok:
            return
        self.finish_on_first_frame = False
        if not self.register_escape():
            QMessageBox.warning(self, 'Esc 快捷鍵無法使用',
                                '請從工作列返回巧截圖，按「完成並預覽」結束擷取。')
        self.hide()
        self.capture_delay.start(550)

    def begin_capture(self):
        try:
            first = self.grab()
            self.stitcher = Stitcher(first, self.fixed.isChecked())
            self.last_observed = first
            self.last_change = None
            if self.finish_on_first_frame:
                self.end()
                return
            self.timer.start()
            self.set_capturing(True)
            hint = '按 Esc 完成並預覽' if self.esc_window is not None else '請按下方按鈕完成'
            notice(self.status, 'active', f'擷取中，已收錄第 1 張。{hint}')
            self.showMinimized()
            # The window can be restored via taskbar to finish capture.
        except Exception as exc:
            self.release_escape()
            self.timer.stop()
            self.stitcher = None
            self.set_capturing(False)
            self.show()
            notice(self.status, 'warning', '截圖失敗，請確認截圖區域。')
            QMessageBox.critical(self, '截圖失敗', str(exc))

    def capture_unobstructed(self):
        return (self.isMinimized() or not self.isVisible()
                or not self.frameGeometry().intersects(QRect(*self.region)))

    def sample(self):
        if self.stitcher is None or not self.capture_unobstructed():
            return
        try:
            frame = self.grab()
            now = time.monotonic()
            if Stitcher.similarity(self.last_observed, frame) > .1:
                # Keep a reliable bridge before the next scroll replaces it.
                if self.last_change is not None:
                    self.stitcher.add(self.last_observed, moving=True)
                self.last_observed = frame
                self.last_change = now
                return
            if self.last_change is None or (now - self.last_change) * 1000 < self.delay.value():
                return
            message = self.stitcher.add(frame)
            self.last_observed = frame
            state = 'active' if message.startswith(('已收錄', '畫面未變化')) else 'warning'
            notice(self.status, state, message)
            self.last_change = None
        except Exception as exc:
            self.timer.stop()
            self.release_escape()
            notice(self.status, 'warning', '擷取已中斷，可完成並預覽已擷取的畫面。')
            self.showNormal()
            QMessageBox.critical(self, '擷取中斷', str(exc))

    def flush_capture(self):
        # Flush the pending frame even when Esc beats the stability timer.
        if self.last_change is not None and self.last_observed is not self.stitcher.frames[-1]:
            self.stitcher.add(self.last_observed)
        if self.timer.isActive() and self.capture_unobstructed():
            final = self.grab()
            if not np.array_equal(self.last_observed, final):
                self.stitcher.add(final)

    def end(self):
        if self.stitcher is None:
            return
        self.release_escape()
        warning = ''
        try:
            self.flush_capture()
        except Exception:
            warning = '末段擷取失敗，已保留先前畫面'
        self.timer.stop()
        try:
            image = self.stitcher.compose()
            self.preview = Preview(image)
            if warning or self.stitcher.rejected:
                notice(self.preview.result, 'warning', warning or '有畫面未能拼接，請檢查接縫及末段')
            notice(self.status, 'done', f'完成 {len(self.stitcher.frames)} 張，{image.shape[1]} × {image.shape[0]} px；略過 {self.stitcher.rejected} 次不可靠比對')
        except Exception as exc:
            notice(self.status, 'warning', '拼接失敗，請重新擷取。')
            QMessageBox.critical(self, '拼接失敗', str(exc))
            return
        finally:
            self.stitcher = None
            self.last_observed = None
            self.set_capturing(False)
            self.showNormal()
        self.preview.show()
        self.preview.raise_()
        self.preview.activateWindow()


def main():
    enable_dpi()
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setApplicationVersion(APP_VERSION)
    # PyInstaller extracts bundled assets into sys._MEIPASS at runtime.
    base = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parent))
    icon_path = base / 'assets' / 'app.ico'
    if icon_path.is_file():
        app.setWindowIcon(QIcon(str(icon_path)))
    win = MainWindow()
    win.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
