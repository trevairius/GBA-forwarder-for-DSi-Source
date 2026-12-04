# Dependency hash locking (private review)

All nine existing dependency versions are unchanged. The lock uses SHA-256 values reported by the maintainer from downloaded Windows x64 / Python 3.13 wheels. Wheel contents and upstream hashes have not been independently verified. The build now requires hashes, binary wheels and explicitly listed packages, and runs pip check. The package index is PyPI.

Build with Build-EXE.cmd on Windows. Local and private cloud builds completed successfully, with all ten functional tests reported as passed for each. GitHub Actions references are pinned to commit SHAs. Licensing clearance and signing remain pending. This is not a public release.
