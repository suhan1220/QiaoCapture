"""Opt-in GitHub Releases checks. Never download or execute release assets."""
import json
import re
import time
from datetime import date, datetime

from PySide6.QtCore import QSettings, Qt, QTimer, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkReply, QNetworkRequest
from PySide6.QtWidgets import (
    QCheckBox, QDialog, QHBoxLayout, QLabel, QPlainTextEdit, QPushButton, QVBoxLayout,
)

from version import APP_NAME, APP_VERSION, GITHUB_OWNER, GITHUB_REPO


MAX_RESPONSE = 512 * 1024


def repository():
    if (re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9-]{0,38}', GITHUB_OWNER)
            and re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*', GITHUB_REPO)):
        return f'{GITHUB_OWNER}/{GITHUB_REPO}'
    return ''


def version_key(version):
    if not re.fullmatch(r'\d{4}\.\d{1,2}\.\d{1,2}(?:\.\d{1,5})?', version):
        raise ValueError('Invalid release version')
    year, month, day, *revision = map(int, version.split('.'))
    return date(year, month, day), revision[0] if revision else 0


def parse_release(data):
    if len(data) > MAX_RESPONSE:
        raise ValueError('Oversized response')
    info = json.loads(data)
    if not isinstance(info, dict) or info.get('draft') is not False or info.get('prerelease') is not False:
        raise ValueError('Expected a published release')
    tag = info.get('tag_name')
    if not isinstance(tag, str) or not tag.startswith('v'):
        raise ValueError('Invalid tag')
    if version_key(tag[1:]) <= version_key(APP_VERSION):
        return None
    body = info.get('body')
    return tag, body[:6000] if isinstance(body, str) and body.strip() else '此版本未提供更新說明。'


class UpdateDialog(QDialog):
    def __init__(self, parent):
        super().__init__(parent)
        self.setWindowTitle(f'{APP_NAME}版本更新')
        self.setMinimumWidth(420)
        self.repo = repository()
        self.settings = QSettings('QiaoCapture', 'Updates')
        self.settings.beginGroup(self.repo or 'offline')
        self.network = None
        self.reply = None
        self.pending = None
        self.reminder = None
        self.timeout = QTimer(self)
        self.timeout.setSingleShot(True)
        self.timeout.timeout.connect(self.abort)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)
        layout.addWidget(QLabel(f'目前版本   v{APP_VERSION}', objectName='heading'))
        self.auto = QCheckBox('啟動時自動檢查更新（每 24 小時最多一次）')
        self.auto.setChecked(bool(self.repo) and self.settings.value('auto', False, type=bool))
        self.auto.setEnabled(bool(self.repo))
        self.auto.toggled.connect(self.set_auto)
        layout.addWidget(self.auto)
        privacy = QLabel('檢查時會連線至 GitHub，對方可見來源 IP。'
                         '不傳送截圖、檔案或裝置識別碼，不會自動下載或安裝。')
        privacy.setWordWrap(True)
        layout.addWidget(privacy)
        self.status = QLabel()
        self.status.setWordWrap(True)
        self.status.setTextFormat(Qt.TextFormat.PlainText)
        layout.addWidget(self.status)
        self.last = QLabel(objectName='muted')
        layout.addWidget(self.last)
        self.show_last_check()
        self.notes = QPlainTextEdit()
        self.notes.setReadOnly(True)
        self.notes.hide()
        layout.addWidget(self.notes)
        self.skip = QCheckBox('略過此版本的自動提醒')
        self.skip.hide()
        layout.addWidget(self.skip)
        row = QHBoxLayout()
        self.check_button = QPushButton('立即檢查更新')
        self.check_button.clicked.connect(lambda: self.check(manual=True))
        self.check_button.setEnabled(bool(self.repo))
        row.addWidget(self.check_button)
        row.addStretch()
        self.dismiss = QPushButton('關閉')
        self.dismiss.clicked.connect(self.reject)
        row.addWidget(self.dismiss)
        self.download = QPushButton('前往下載新版', objectName='primary')
        self.download.clicked.connect(self.open_release)
        self.download.hide()
        row.addWidget(self.download)
        layout.addLayout(row)
        if not self.repo:
            self.status.setText('尚未設定官方 GitHub 儲存庫，更新檢查已停用。')

    def set_auto(self, enabled):
        self.settings.setValue('auto', enabled)
        if not enabled:
            self.reminder = None
            if self.reply is not None and not self.manual:
                self.reply.abort()

    def show_last_check(self):
        raw = self.settings.value('checked', 0, type=int)
        stamp = datetime.fromtimestamp(raw).strftime('%Y/%m/%d %H:%M') if raw else '尚未檢查'
        self.last.setText('上次查詢時間   ' + stamp)

    def check(self, manual=False):
        if not self.repo or self.reply is not None:
            return
        now = int(time.time())
        last = self.settings.value('checked', 0, type=int)
        if not manual and (not self.auto.isChecked() or 0 <= now - last < 86400):
            return
        self.manual = manual
        self.settings.setValue('checked', now)
        self.show_last_check()
        self.check_button.setEnabled(False)
        self.status.setText('正在查詢 GitHub…')
        self.set_release(None)
        if self.network is None:
            self.network = QNetworkAccessManager(self)
        request = QNetworkRequest(QUrl(f'https://api.github.com/repos/{self.repo}/releases/latest'))
        request.setAttribute(QNetworkRequest.Attribute.RedirectPolicyAttribute,
                             QNetworkRequest.RedirectPolicy.ManualRedirectPolicy)
        request.setRawHeader(b'User-Agent', b'QiaoCapture')
        request.setRawHeader(b'Accept', b'application/vnd.github+json')
        self.reply = self.network.get(request)
        self.reply.setReadBufferSize(MAX_RESPONSE + 1)
        self.reply.readyRead.connect(self.limit_response)
        self.reply.finished.connect(self.complete)
        self.timeout.start(5000)

    def limit_response(self):
        if self.reply is not None and self.reply.bytesAvailable() > MAX_RESPONSE:
            self.abort()

    def abort(self):
        if self.reply is not None:
            self.reply.abort()

    def complete(self):
        self.timeout.stop()
        reply, self.reply = self.reply, None
        self.check_button.setEnabled(True)
        reply.deleteLater()
        code = reply.attribute(QNetworkRequest.Attribute.HttpStatusCodeAttribute)
        if code == 404:
            self.status.setText('尚無可用的正式版本，或儲存庫尚未公開。')
            return
        if code != 200 or reply.error() != QNetworkReply.NetworkError.NoError:
            self.status.setText('無法取得更新資訊，請稍後再試。')
            return
        try:
            release = parse_release(bytes(reply.readAll()))
        except (ValueError, RecursionError):
            self.status.setText('無法辨識版本資訊，請稍後再試。')
            return
        if not release:
            self.status.setText('目前沒有更新的正式版本。')
            return
        if not self.manual and self.settings.value('skipped') == release[0]:
            self.status.setText('已略過此版本，可手動重新檢查。')
            return
        self.set_release(release)
        if not self.manual and self.auto.isChecked() and not self.isVisible():
            self.reminder = release
            self.show_reminder()

    def show_reminder(self):
        if not self.reminder:
            return
        parent = self.parentWidget()
        if parent.isActiveWindow() and parent.stitcher is None and not parent.capture_delay.isActive():
            self.open()

    def set_release(self, release):
        self.pending = release
        self.reminder = None
        for widget in (self.notes, self.skip, self.download):
            widget.setVisible(bool(release))
        self.dismiss.setText('稍後提醒' if release else '關閉')
        if release:
            tag, notes = release
            self.status.setText(f'發現新版 {tag}')
            self.notes.setPlainText(notes)
            self.skip.setChecked(self.settings.value('skipped') == tag)

    def open_release(self):
        if self.pending:
            url = QUrl(f'https://github.com/{self.repo}/releases/tag/{self.pending[0]}')
            if QDesktopServices.openUrl(url):
                self.accept()
            else:
                self.status.setText('無法開啟瀏覽器，請檢查預設瀏覽器設定。')

    def done(self, result):
        self.reminder = None
        if self.pending:
            self.settings.setValue('skipped', self.pending[0] if self.skip.isChecked() else '')
        super().done(result)
