# Build verification - v1.7.4

Verification date: 2026-12-04. Results reported by the project maintainer, not third-party certification.

## Source revision

Tested public source revision: `2f8f79e467e9d76ef4fe2c451c1c2f97f06a033d`.

## DSi template

| Verification | Result |
|---|---|
| Isolated SDK reconstruction | PASS |
| SDK integrity | 1713/1713 PASS |
| Reordered archive member integrity | 62/62 MATCH |
| Template size | 368640 bytes |
| Identical template bytes | 368640/368640 |
| Differing bytes | 0 |
| Template SHA-256 | EXACT MATCH |
| Linker maps examined | 3 |
| Required libraries | 9/9 PASS |
| External or unresolved absolute LOAD references | 0 |
| Legacy compiled objects substituted | No |

Template SHA-256:

    e94d352a639bc16b546155c5a2231fd0372ec8dcc4ca4d13dd486fb0fb8a2663

Linker verification covered recorded absolute LOAD references, not every possible dependency.

## Windows application

| Verification | Result |
|---|---|
| Fresh public checkout | PASS |
| Python | 3.13.17 x64 |
| Application inputs | 7/7 PASS |
| Compilation | PASS |
| Dependency verification | PASS |
| Executable size | 22476089 bytes |
| File version | 1.7.4.0 |
| Product version | 1.7.4 |
| Checksum sidecar | EXACT MATCH |
| Signature | NotSigned |
| Preserved artifacts | 2/2 PASS |

Observed executable SHA-256:

    2c2326cd0b13309016ed96a050fd60c35fcf63f42a372ef87e1b119d28c76f56

This identifies the tested executable, not a mandatory hash for future builds.

## Functional testing

| Test | Local | Cloud | Independent |
|---|---|---|---|
| Application launch and version | PASS | PASS | PASS |
| ROM selection and drag-and-drop | PASS | PASS | PASS |
| Game identification and metadata | PASS | PASS | PASS |
| Default artwork | PASS | PASS | PASS |
| Custom artwork and drag-and-drop | PASS | PASS | PASS |
| Redesigned Virtual DSi Preview | PASS | PASS | PASS |
| Forwarder generation | PASS | PASS | PASS |
| SD card and safe eject | PASS | PASS | PASS |
| Physical DSi without custom artwork | PASS | PASS | PASS |
| Physical DSi with custom artwork | PASS | PASS | PASS |
| Total | 10/10 | 10/10 | 10/10 |

Combined results: 30/30 PASS. Reported failures: 0. Independent build observations: None.

## Limitations

- The maintainer reports that devkitPro confirmed the identity of the historical compiler package. Independent cryptographic verification was not performed, and the compiler was not rebuilt from source.
- Reconstruction was performed by the maintainer, not a third-party auditor.
- Windows executable byte-for-byte reproducibility has not been established.
- Functional testing is not a comprehensive security audit.
- Code-signing approval is not established by these results.


## Subsequent branding-only build

A separate Windows build was completed on 2026-12-08 using
Python 3.13.17 and PyInstaller 6.22.3.

Executable: GBAForwarderStandalone-v1.7.4.exe
File version: 1.7.4.0
Product version: 1.7.4
Size: 22521882 bytes
Signature status: NotSigned

SHA256:
b1f5351bac9c1d4e4ab70710d1b0b801f7d7c48892e8a946628c9180979dc1d5

The isolated build completed successfully. All seven
hash-locked build inputs were verified.

Comparison against the original verified executable:

- Outer archive entries: 1106 in each executable.
- Identical extracted entries: 1104.
- Changed extracted entries: Forwarder.ico and base_library.zip.
- Native binaries: 43/43 exact SHA256 matches.
- Python PYZ module inventory: 547/547 matching names.
- PYZ archive: byte-identical.
- Base library: 154/154 identical extracted file contents.
- Base library ZIP entry ordering differs.
- Added or removed embedded entries: zero.
- Embedded replacement artwork: verified.
- Embedded DSi template: exact binary match.

The maintainer reported 6/6 visual checks and 8/8 targeted
branding regression checks passed.

The historical 30/30 functional results apply to earlier
builds and were not repeated for this branding candidate.

Complete executable byte reproducibility, independent
security certification and independent legal clearance
have not been established.
