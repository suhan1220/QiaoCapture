# QiaoCapture (巧截圖)

[繁體中文](README.md) · [Downloads](https://github.com/suhan1220/QiaoCapture/releases) · [Privacy policy](PRIVACY.md) · [Code signing policy](CODE_SIGNING.md)

QiaoCapture captures a rectangular region of the Windows desktop. Scroll through a document, dialog or application panel at your own pace and QiaoCapture stitches overlapping frames into a single PNG. The interface is in Traditional Chinese. Capture works offline without an account.

## Windows 10 and 11, x64

The [v2026.12.24.3 release](https://github.com/suhan1220/QiaoCapture/releases/tag/v2026.12.24.3) contains an **unsigned** portable application. Its ZIP was built from commit [58ff082](https://github.com/suhan1220/QiaoCapture/commit/58ff08288d98b6fca56199ee02b75550e939e905). The tag points to a later commit that fixes the delay control arrows. The original ZIP does not include that fix. See the [build record](SBOM/rc3/README.md) for outstanding checks.

1. Download `QiaoCapture-Windows-x64.zip` and `SHA256SUMS.txt` from the same release. In PowerShell, run `Get-FileHash .\QiaoCapture-Windows-x64.zip -Algorithm SHA256`. Compare the entire result with the checksum and the [recorded digest](SBOM/rc3/SHA256SUMS.txt). Stop if they differ.
2. Extract the entire archive into a new folder. Keep `_internal` next to `QiaoCapture.exe`. Python is not required. If security software blocks the app, follow your organization's security review process.
3. Open `QiaoCapture\QiaoCapture.exe`. Select **選取截圖區域** and drag around the scrolling content, excluding fixed toolbars. Press Esc to cancel selection.
4. Choose **開始長截圖**, then **開始擷取**. Scroll less than half a screen at a time and pause between movements. For a single frame, leave the content still.
5. Wait for the last frame to settle, press Esc and check the preview for gaps or repeated rows before saving the PNG.

## Build and review

Use a clean Git checkout on Windows x64 with CPython 3.14.11 and the Python launcher. From the repository root, run `.\build_exe.bat` in PowerShell. Network access is required for dependencies and the vulnerability audit. The script verifies the dependency lock, runs tests and packages the app with PyInstaller. Use the output directory printed at the end. Each build has its own manifest and checksum.

The [Windows build workflow](.github/workflows/build.yml) builds an unsigned candidate on GitHub Actions. It uploads the manifest, audit report and checksum for review. A CI build does not sign the application or publish a release.

## License and security

The project's own code uses the [MIT License](LICENSE). See the [notice](NOTICE.md), [icon terms](assets/ASSETS_LICENSE.md) and [third-party review](THIRD_PARTY_LICENSES/REVIEW.md) for other components. Report security issues privately as described in [SECURITY.md](SECURITY.md). Do not include sensitive screenshots in public issues.
