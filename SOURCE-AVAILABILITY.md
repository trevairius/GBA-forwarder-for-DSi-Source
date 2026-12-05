# Source availability — v1.7.4

Original application source and build scripts are at the repository root. Modified NTR Forwarder source is under `template/Template-Source-v1.7.3`. Upstream: https://github.com/RocketRobz/NTR_Forwarder at commit `722da5cf839ed19b784135d0ed88a805ceff316a`, SD_Card/sd.

## Legacy SDK references
The following are recorded dependency revisions, not proof of exact linked-object provenance.

- https://github.com/devkitPro/devkitarm-crtls/tree/9788af74f0f3cfd903cffdc903d514fc073a0f95 (v1.2.6)
- https://github.com/devkitPro/devkitarm-rules/tree/ab0f5c46edaf0d3e7d582bf0e66430dbde92a902 (v1.5.1)
- https://github.com/devkitPro/libfat/tree/fef8efe371e97b5b2281c6a8f6e4ba6c46f7dd12 (v1.1.5)
- https://github.com/devkitPro/libnds/tree/04ff07cd2ac0f3f0c13adc7d54fd2c5b850341d8 (v1.8.3)
- https://github.com/devkitPro/maxmod/tree/0cd8a5d998828db406a9cef8944b8237a544178f (v1.0.13)
- devkitARM r65 build scripts: https://github.com/devkitPro/buildscripts/tree/devkitARM_r65
- GCC 14.2.0; Newlib 4.4.0.20231231: https://sourceware.org/pub/newlib/newlib-4.4.0.20231231.tar.gz
- ndstool 2.3.1

Windows dependencies are pinned in requirements-build.txt.

The source edition includes the verified compiled DSi template and the following companion archives:

- [Corresponding source](distribution/GBA-Forwarder-Generator-v1.7.4-Corresponding-Source.zip)
- [Distribution licenses](distribution/GBA-Forwarder-Generator-v1.7.4-Distribution-Licenses.zip)
- [SHA-256 checksums](distribution/SHA256SUMS.txt)

The source archive includes modified template source, build scripts, collected SDK source archives, Newlib source and patches, and selected Windows dependency source materials.

The license archive includes collected template, SDK runtime and Windows dependency license notices.

These archives preserve the verified preparation records, including historical draft statements and review qualifications. Their inclusion does not independently establish completeness of every applicable source obligation.

The archived historical private build workflow is retained for provenance and is not an active public signing workflow.

No standalone Windows executable is supplied in this repository.
