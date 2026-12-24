# QiaoCapture privacy policy

This policy covers the QiaoCapture Windows desktop application maintained by [suhan1220](https://github.com/suhan1220).

## Screen content and saved files

The app processes selected screen regions, overlapping frames and previews locally in memory. It writes a PNG to the location you select when saving. QiaoCapture does not send screenshots to the maintainer, GitHub or an AI service. If you choose a network drive or a synchronized folder, that service may transfer the saved file. Review screenshots for private information before sharing.

## Optional network access

Capture requires no account or internet connection. The app has no usage analytics or advertising. Automatic update checks are off by default.

- Selecting **立即檢查更新** requests the latest release from `https://api.github.com/repos/suhan1220/QiaoCapture/releases/latest` over HTTPS. Enabling startup checks permits this request at startup, at most once every 24 hours. Manual checks remain available.
- GitHub receives the connection's IP address and request metadata, including the QiaoCapture user agent. The request does not include screenshots, local files, a device identifier or the installed version.
- Selecting **前往下載新版** opens a GitHub release page in your default browser. Browser settings and the [GitHub General Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement) apply. QiaoCapture does not automatically download or install updates.

## Local preferences and controls

The app uses Windows user settings through Qt QSettings to store the automatic check preference, the last check time and a skipped release tag. These preferences can persist after you delete the portable folder. To stop startup requests, open **版本更新** and uncheck **啟動時自動檢查更新**. You control the retention and deletion of saved PNG files.

For privacy questions, contact the [maintainer](https://github.com/suhan1220). Follow the [private reporting guidance](SECURITY.md) for sensitive security reports.
