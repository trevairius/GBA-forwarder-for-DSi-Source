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


## Subsequent branding candidate source availability

The original unsigned v1.7.4 preview was publicly released
and its downloadable assets were checksum verified.

The subsequent branding candidate is identified by the
following standalone executable SHA256:

b1f5351bac9c1d4e4ab70710d1b0b801f7d7c48892e8a946628c9180979dc1d5

Its updated corresponding-source package contains the
replacement artwork, matching build input manifest,
unchanged application source, unchanged PyInstaller
specification and verified embedded DSi template.

The existing SDK and Windows dependency source materials
are retained. Embedded native binaries match 43/43,
Python base library file contents match 154/154, and the
embedded PYZ archive is byte-identical.

The original preview assets remain separate from the
subsequent branding candidate.

Public release and source download locations:

https://github.com/trevairius/GBA-forwarder-for-DSi-Source/releases

The branding candidate requires its own matching source
and license packages and separate publication approval.
Earlier preview packages must not be represented as
the updated branding candidate's corresponding source.

Historical source availability and permission qualifications
remain applicable. Complete independent source-to-binary
correspondence and legal clearance are not established.


## Authorized branding preview distribution index - v1.7.4-preview.2

Distribution preparation date: 2026-12-08.

The maintainer authorized a separate unsigned branding
prerelease under the tag `v1.7.4-preview.2`.

The application version remains 1.7.4. The original
`v1.7.4-preview` release and distribution materials
remain preserved.

### Branding preview distribution materials

- [Corresponding-source archive](distribution/v1.7.4-preview.2/GBA-Forwarder-Generator-v1.7.4-Corresponding-Source.zip)
- [Distribution-license archive](distribution/v1.7.4-preview.2/GBA-Forwarder-Generator-v1.7.4-Distribution-Licenses.zip)
- [Repository archive checksums](distribution/v1.7.4-preview.2/SHA256SUMS.txt)

Authorized executable:

GBAForwarderStandalone-v1.7.4.exe

Executable size: 22521882 bytes.

Executable SHA-256:

b1f5351bac9c1d4e4ab70710d1b0b801f7d7c48892e8a946628c9180979dc1d5

Corresponding-source archive SHA-256:

b4121c2d74693417d53573bd84f815ff2d10c8fa6c4f2ceb1133ac84c4720812

Distribution-license archive SHA-256:

2a3118900edd09287ea2f7e331924ec10bf964a41c5ae4e7bdadad3223842c71

### Release availability

The executable is intended for distribution as a GitHub
prerelease asset, not as a tracked source repository file.

Official release listing:

https://github.com/trevairius/GBA-forwarder-for-DSi-Source/releases

Publication remained pending when this index was prepared.

The release-specific SHA256SUMS.txt covers the executable
and both distribution archives. The repository checksum
manifest covers only the two repository archives.

### Historical records and licensing

Earlier source availability records remain preserved as
historical documentation.

The corresponding-source archive includes the subsequent
candidate-specific maintainer authorization in
Documentation/RELEASE-POLICY.md.

Archived preparation records may describe an earlier
pending-authorization state.

This public repository index is maintained outside the
corresponding-source archive to avoid circular archive
checksum references.

Existing licensing terms, applicable source availability
obligations, redistribution conditions, third-party
notices and security reporting procedures remain applicable.

The branding executable remains unsigned. SignPath approval
has not been obtained. Independent legal and security
certification and complete Windows executable
reproducibility remain unestablished.
