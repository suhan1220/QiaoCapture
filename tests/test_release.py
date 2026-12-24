import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import numpy as np
import cv2
from PySide6.QtCore import QPoint, Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QStyle, QStyleOptionSpinBox

from main import MainWindow, Preview, SelectionOverlay
from scripts.package_zip import check_inventory


class ReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_delay_arrows_and_clicks(self):
        window = MainWindow()
        self.addCleanup(window.close)
        spin = window.delay
        spin.ensurePolished()
        spin.resize(spin.sizeHint())
        option = QStyleOptionSpinBox()
        spin.initStyleOption(option)
        self.assertEqual(spin.value(), 650)
        for control, expected in ((QStyle.SC_SpinBoxUp, 750), (QStyle.SC_SpinBoxDown, 650)):
            rect = spin.style().subControlRect(QStyle.CC_SpinBox, option, control, spin)
            # Check the interior for an arrow, excluding the button border.
            image = spin.grab(rect.adjusted(3, 2, -3, -2)).toImage()
            self.assertTrue(any(image.pixelColor(x, y).lightness() < 170
                                for y in range(image.height()) for x in range(image.width())))
            QTest.mouseClick(spin, Qt.MouseButton.LeftButton, pos=rect.center())
            self.assertEqual(spin.value(), expected)

    def test_selection_and_cancel(self):
        for cancel in (False, True):
            overlay = SelectionOverlay()
            selected, cancelled = [], []
            overlay.selected.connect(selected.append)
            overlay.cancelled.connect(lambda: cancelled.append(True))
            overlay.show()
            if cancel:
                QTest.keyClick(overlay, Qt.Key.Key_Escape)
                self.assertEqual(cancelled, [True])
                self.assertFalse(selected)
            else:
                button = Qt.MouseButton.LeftButton
                QTest.mousePress(overlay, button, pos=QPoint(25, 25))
                QTest.mouseMove(overlay, QPoint(124, 104))
                QTest.mouseRelease(overlay, button, pos=QPoint(124, 104))
                self.assertEqual(selected[0][2:], (100, 80))

    def test_preview_png(self):
        pixels = np.random.default_rng(18).integers(0, 256, (1510, 321, 3), dtype=np.uint8)
        preview = Preview(pixels)
        self.addCleanup(preview.close)
        preview.show()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / '長截圖 測試.png'
            with patch('main.QFileDialog.getSaveFileName', return_value=(str(path), 'PNG')):
                preview.save()
            data = path.read_bytes()
            self.assertTrue(data.startswith(b'\x89PNG\r\n\x1a\n'))
            decoded = cv2.imdecode(np.frombuffer(data, dtype=np.uint8), cv2.IMREAD_UNCHANGED)
            np.testing.assert_array_equal(decoded, pixels)

    def test_png_failure(self):
        preview = Preview(np.zeros((10, 11, 3), dtype=np.uint8))
        self.addCleanup(preview.close)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'missing' / 'test.png'
            with patch('main.QFileDialog.getSaveFileName', return_value=(str(path), 'PNG')), \
                    patch('main.QMessageBox.critical') as error:
                preview.save()
            error.assert_called_once()
            self.assertFalse(path.exists())

    def test_inventory(self):
        base = 'QiaoCapture/_internal/'
        files = [base + p for p in (
            'cv2/cv2.pyd', 'PySide6/Qt6Core.dll', 'PySide6/Qt6Gui.dll',
            'PySide6/Qt6Network.dll', 'PySide6/Qt6Widgets.dll',
            'PySide6/plugins/platforms/qwindows.dll', 'numpy/_core/_multiarray_umath.cp314.pyd',
        )]
        check_inventory(files)
        for extra in ('PIL/_imaging.cp314-win_amd64.pyd', 'PIL/Image.py', 'Qt6VirtualKeyboard.dll', 'qtvirtualkeyboardplugin.dll',
                      'Qt6Multimedia.dll', 'QtWebEngineProcess.exe', 'avcodec-61.dll',
                      'cv2/opencv_videoio_ffmpeg4140_64.dll'):
            for prefix in (base, 'QiaoCapture/', 'QiaoCapture/THIRD_PARTY_LICENSES/'):
                with self.assertRaises(ValueError):
                    check_inventory(files + [prefix + extra])
        with self.assertRaises(ValueError):
            check_inventory(files[1:])
