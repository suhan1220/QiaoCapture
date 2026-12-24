# Code signing policy

## Current status

The QiaoCapture executable distributed in [v2026.12.24.3](https://github.com/suhan1220/QiaoCapture/releases/tag/v2026.12.24.3) is **unsigned**. The project is preparing to apply to SignPath Foundation. No approval or signing service is claimed. SHA-256 checksums help compare files but do not authenticate the publisher.

## Proposed signing process

If accepted and once signing is active, the following attribution will apply to releases explicitly identified as signed:

Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).

| Responsibility | Project member |
| --- | --- |
| Committer and reviewer | [suhan1220](https://github.com/suhan1220) |
| Manual signing approver | [suhan1220](https://github.com/suhan1220) |

The maintainer reviews external contributions, including changes to dependencies, packaging scripts and workflows. Each proposed signing request requires manual approval after reviewing the source commit, build provenance, test results, dependency audit and distribution requirements. Only the project-owned executable is intended for signing. Bundled third-party components retain their original signatures and licenses.

The [Windows workflow](.github/workflows/build.yml) currently builds unsigned candidates. Future signed releases must come from a verifiable build of the public repository. The maintainer will verify the signature before packaging and publish checksums for the final archive. Each release page will state the signing status of its own download.

See the [privacy policy](PRIVACY.md) for local screenshot processing and optional GitHub update requests.
