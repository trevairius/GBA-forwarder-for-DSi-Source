# v1.7.4 release candidate test record

Maintainer-reported results, 2026-12-04. Source build revision: `f624183d1736bde2d6eb608f024c3b22e1d8c00d`.

| Test | Local | Private cloud |
|---|---|---|
| Application launch and version | Passed | Passed |
| ROM selection and drag-and-drop | Passed | Passed |
| Game identification and metadata | Passed | Passed |
| Default artwork | Passed | Passed |
| Custom artwork selection and drag-and-drop | Passed | Passed |
| Redesigned Forwarder Preview, navigation, accents and photos | Passed | Passed |
| Forwarder generation | Passed | Passed |
| SD detection, file operations and eject | Passed | Passed |
| Physical DSi launch without custom artwork | Passed | Passed |
| Physical DSi launch with custom artwork | Passed | Passed |

Both builds: 10/10 passed; four physical DSi launch tests passed in total.

| Unsigned executable | Bytes | SHA256 |
|---|---:|---|
| Local | 22474906 | `2ca6b565f942fec311055a4cd5e1ef6ddabfa6fb31ffa42ccf44282ee11ac024` |
| Cloud | 23461304 | `77040e0d2f70eae20d06787e215a0a235993b579f2e6dca293ea8c98c7bb474b` |

Cloud checksum matched its sidecar; version 1.7.4.0 / 1.7.4; signature status NotSigned. These are maintainer-reported functional results, not independent runtime testing, security certification or legal clearance. Signing requires a new checksum and verification. The subsequent independent public source build also passed all ten functional tests. See BUILD-VERIFICATION.md for the combined 30/30 results.


## Subsequent branding regression verification

Maintainer-reported visual checks:

- File Explorer icon: PASS.
- Application title bar icon: PASS.
- Windows taskbar icon: PASS.
- Alt+Tab icon: PASS.
- Application startup: PASS.
- Application shutdown: PASS.

Maintainer-reported functional checks:

- Default purple GBA artwork rendering: PASS.
- Default artwork Forwarder Preview: PASS.
- Default artwork forwarder generation: PASS.
- Default artwork display on physical DSi: PASS.
- Default artwork physical DSi game launch: PASS.
- Custom artwork overrides default artwork: PASS.
- Custom artwork forwarder generation: PASS.
- Custom artwork physical DSi game launch: PASS.

Visual verification: 6/6.
Targeted functional verification: 8/8.
Combined branding verification: 14/14.
Reported failures: zero.

The earlier 30/30 results remain historical verification
records for the preceding builds.
