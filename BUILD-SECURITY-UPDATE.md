# Dependency hash locking (private review)

All nine existing dependency versions are unchanged. The lock uses SHA-256 values reported by the maintainer from downloaded Windows x64 / Python 3.13 wheels. Wheel contents and upstream hashes have not been independently verified. The build now requires hashes, binary wheels and explicitly listed packages, and runs pip check. The package index is PyPI.

Build with Build-EXE.cmd on Windows. Local, private cloud and independent public source builds completed successfully, with ten functional tests reported as passed for each (30/30 combined). See BUILD-VERIFICATION.md. GitHub Actions references are pinned to commit SHAs. Licensing clearance and signing remain pending. This is not a public release.


## Subsequent public release and branding status

The original verified unsigned v1.7.4 preview was publicly
released through GitHub Releases. Its public downloads
were checksum verified by the maintainer.

A subsequent branding-only Windows candidate was built
using the existing hash-locked dependency requirements.

Native dependency binaries match the original executable
(43/43). Python base library file contents match (154/154).
The embedded PYZ archive and DSi template are byte-identical.

The maintainer reported 14/14 targeted branding checks
passed. Historical 30/30 functional results apply to the
earlier builds.

The subsequent branding candidate remains unsigned and
requires updated distribution materials and separate
publication authorization.

SignPath approval and official signed publication remain
pending. These results are not security certification.
