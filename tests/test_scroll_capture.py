"""Exercise capture timing without reading the desktop or registering hotkeys."""
import os
import unittest
from unittest.mock import Mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import cv2
import numpy as np
from PySide6.QtWidgets import QApplication

from main import MainWindow


class ScrollCaptureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])
        cls.app.setQuitOnLastWindowClosed(False)
        cls.page = np.random.default_rng(123).integers(0, 256, (5000, 700, 3), dtype=np.uint8)

    def capture(self, offsets, page=None, fail_last=False):
        if page is None:
            page = self.page
        win = MainWindow()
        self.addCleanup(win.close)
        win.region = (0, 0, 700, 600)
        frames = [page[y:y + 600] for y in offsets]
        if fail_last:
            frames.append(OSError('capture interrupted'))
        win.grab = Mock(side_effect=frames)
        win.begin_capture()
        for _ in frames[1:-1]:
            win.sample()
        win.end()
        self.addCleanup(win.preview.close)
        self.assertFalse(win.timer.isActive())
        self.assertEqual(win.grab.call_count, len(frames))
        self.assertEqual(win.preview.result.property('state'), 'warning' if fail_last else 'done')
        np.testing.assert_array_equal(win.preview.image, page[:offsets[-1] + 600])

    def test_finish_before_next_tick(self):
        for shift in (0, 9, 290):
            with self.subTest(shift=shift):
                self.capture([0, shift])

    def test_continuous_scroll_and_pending_tail(self):
        self.capture(range(0, 4050, 52))
        self.capture([0, 420, 840, 1260, 1300])

    def test_repeating_table_with_whitespace(self):
        for spacing in (32, 60, 96, 127):
            with self.subTest(spacing=spacing):
                page = np.full((1800, 700, 3), 255, np.uint8)
                for i, y in enumerate(range(35, len(page), spacing)):
                    cv2.putText(page, f'Item {i:04d}  AB 009', (112, y),
                                cv2.FONT_HERSHEY_SIMPLEX, .65, (0, 0, 0), 1, cv2.LINE_AA)
                    cv2.line(page, (0, y + 10), (699, y + 10), (200, 200, 200), 1)
                self.capture([0, 240, 480, 720, 820, 835], page)

    def test_failed_last_grab_preserves_pending_frame(self):
        self.capture([0, 180], fail_last=True)
