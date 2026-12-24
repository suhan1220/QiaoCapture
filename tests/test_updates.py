import json
import os
import tempfile
import unittest
from unittest.mock import Mock, patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QSettings
from PySide6.QtNetwork import QNetworkReply, QNetworkRequest
from PySide6.QtWidgets import QApplication

import updates
from main import MainWindow


def release(tag='v2026.12.19', **extra):
    data = dict(tag_name=tag, draft=False, prerelease=False, body='<b>plain text</b>',
                html_url='https://example.org/untrusted')
    return json.dumps(dict(data, **extra)).encode()


class UpdateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        temp = self.enterContext(tempfile.TemporaryDirectory())
        self.settings = QSettings(temp + '/prefs.ini', QSettings.Format.IniFormat)
        self.enterContext(patch.object(updates, 'QSettings', return_value=self.settings))
        self.enterContext(patch.object(updates, 'APP_VERSION', '2026.12.18'))
        self.manager = self.enterContext(patch.object(updates, 'QNetworkAccessManager'))
        self.network = self.manager.return_value
        self.reply = self.network.get.return_value
        self.reply.attribute.return_value = 200
        self.reply.error.return_value = QNetworkReply.NetworkError.NoError
        self.reply.readAll.return_value = release()

    def window(self, owner='demo'):
        with patch.object(updates, 'GITHUB_OWNER', owner):
            win = MainWindow()
        self.addCleanup(win.close)
        self.app.processEvents()
        return win

    def test_close_cancels_startup_check(self):
        self.settings.setValue('demo/QiaoCapture/auto', True)
        with patch.object(updates, 'GITHUB_OWNER', 'demo'):
            win = MainWindow()
        self.addCleanup(win.close)
        win.close()
        self.app.processEvents()
        self.manager.assert_not_called()

    def test_startup_check_when_enabled(self):
        self.settings.setValue('demo/QiaoCapture/auto', True)
        self.window()
        self.network.get.assert_called_once()

    def test_offline_by_default(self):
        win = self.window('')
        win.updates.check(manual=True)
        self.assertFalse(win.updates.check_button.isEnabled())
        self.assertFalse(win.updates.auto.isEnabled())
        self.manager.assert_not_called()

    def test_versions_and_malformed_data(self):
        self.assertIsNone(updates.parse_release(release('v2026.12.18')))
        self.assertIsNone(updates.parse_release(release('v2026.9.30')))
        self.assertTrue(updates.parse_release(release('v2026.12.18.1')))
        for data in (release(draft=True), release(prerelease=True), release('v2026.02.31'),
                     release('v2026.12.19/../other'), b'{}', b'x' * (updates.MAX_RESPONSE + 1)):
            with self.assertRaises(ValueError):
                updates.parse_release(data)

    def test_manual_check_and_trusted_download(self):
        dialog = self.window().updates
        self.manager.assert_not_called()
        dialog.check_button.click()
        req = self.network.get.call_args.args[0]
        self.assertEqual(req.url().toString(), 'https://api.github.com/repos/demo/QiaoCapture/releases/latest')
        self.assertEqual(req.attribute(QNetworkRequest.Attribute.RedirectPolicyAttribute),
                         QNetworkRequest.RedirectPolicy.ManualRedirectPolicy)
        self.assertEqual(dialog.timeout.interval(), 5000)
        dialog.complete()
        self.assertEqual(dialog.notes.toPlainText(), '<b>plain text</b>')
        with patch.object(updates, 'QDesktopServices') as browser:
            dialog.open_release()
            self.assertEqual(browser.openUrl.call_args.args[0].toString(),
                             'https://github.com/demo/QiaoCapture/releases/tag/v2026.12.19')

    def test_remind_later_skip_and_manual_override(self):
        win = self.window()
        dialog = win.updates
        dialog.auto.setChecked(True)
        win.stitcher = Mock()
        with patch.object(win, 'isActiveWindow', return_value=True):
            dialog.check()
            dialog.complete()
            self.assertFalse(dialog.isVisible())
            win.stitcher = None
            dialog.show_reminder()
            self.assertTrue(dialog.isVisible())
            dialog.reject()
            dialog.check()
            self.network.get.assert_called_once()
            self.settings.setValue('checked', 0)
            dialog.check()
            dialog.complete()
            self.assertTrue(dialog.isVisible())
            dialog.skip.setChecked(True)
            dialog.reject()
            self.settings.setValue('checked', 0)
            dialog.check()
            dialog.complete()
            self.assertIsNone(dialog.pending)
            dialog.check(manual=True)
            dialog.complete()
            self.assertEqual(dialog.pending[0], 'v2026.12.19')

    def test_network_error_and_timeout(self):
        dialog = self.window().updates
        dialog.check(manual=True)
        dialog.timeout.timeout.emit()
        self.reply.abort.assert_called_once()
        self.reply.attribute.return_value = 302
        dialog.complete()
        self.assertIsNone(dialog.pending)
        self.assertTrue(dialog.check_button.isEnabled())
