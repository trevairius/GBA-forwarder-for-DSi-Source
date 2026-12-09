# Release and Signing Policy

Project: GBA Forwarder for DSi
Status: Proposed release policy for source edition

## Maintainer responsibilities

The project maintainer is responsible for:

- Reviewing source code changes.
- Reviewing dependency changes.
- Preserving applicable license notices.
- Approving release versions.
- Reviewing automated build results.
- Authorizing official release publication.
- Approving code signing requests.

## Build integrity

Official release candidates should be produced
using the approved automated build workflow.

Build dependencies must remain version-pinned
and hash-locked.

GitHub Actions references must remain pinned
to reviewed commit SHAs.

Changes to build scripts, workflow permissions
or dependency requirements require review.

## Release approval

Before approving a release, the maintainer must:

1. Review the source revision.
2. Verify successful automated build results.
3. Complete applicable functional testing.
4. Verify the unsigned artifact checksum.
5. Review applicable licensing obligations.
6. Approve the release candidate for signing.

## Code signing

Signing must be restricted to authorized
release artifacts and approved source revisions.

Unreviewed contributions and arbitrary uploaded
executables must not be eligible for signing.

Signing credentials must not be committed to
the repository or included in release packages.

Signing requests must follow the approved
signing provider configuration.

## Signed release verification

Before publishing a signed release:

- Verify the digital signature.
- Verify the expected signing identity.
- Generate a new SHA256 checksum.
- Verify the final release package.
- Complete applicable functional verification.
- Include required license and source information.

## Incident response

If an official release is suspected of being
compromised, suspend further release approvals,
investigate the affected artifacts and notify
the signing provider where applicable.

## Current restrictions

The original development repository remains private. This separate source edition permits the verified root GBA-Template.nds and companion source and license archives following publication review. Standalone Windows executables remain excluded from the source tree. The narrowly scoped unsigned preview exception below permits distribution through GitHub Releases only. An active executable workflow remains excluded pending review.

No signing provider is currently configured.

Preliminary SignPath eligibility feedback does
not constitute formal signing approval.

This policy describes intended controls.
The maintainer confirmed two-factor authentication, read-only default workflow permissions, disabled Actions pull-request approval, and enabled dependency graph and Dependabot alerts and security updates. Review security alerts before release approval. The maintainer subsequently confirmed baseline security controls for the public source repository, including dependency monitoring, secret scanning, push protection, restricted default workflow permissions and protection against main branch deletion and force pushes. Final release workflow protections and signing authorization remain pending.

## Unsigned v1.7.4 preview exception

The maintainer may authorize a clearly labeled unsigned
v1.7.4 GitHub pre-release using the previously reviewed
standalone Windows executable.

Authorized executable:
GBAForwarderStandalone-v1.7.4.exe

SHA256:
2c2326cd0b13309016ed96a050fd60c35fcf63f42a372ef87e1b119d28c76f56

The preview must:

- Be identified as an unsigned pre-release.
- Include the reviewed corresponding-source archive.
- Include the reviewed distribution-license archive.
- Include SHA256 checksums for all three release assets.
- Disclose the absence of a digital signature.
- Provide private vulnerability reporting.
- Receive final maintainer publication authorization.

The preview must not be represented as a signed release,
a SignPath-approved artifact or a security-certified build.

This exception does not authorize other unsigned binaries,
unreviewed executables or arbitrary signing requests.

The official signed release remains subject to the approved
build workflow, signing authorization and verification
requirements described above.


## Authorized unsigned branding preview - v1.7.4-preview.2

Maintainer authorization date: 2026-12-08.

The maintainer explicitly authorized the verified GBA
Forwarder Generator v1.7.4 branding executable for
publication as a separate unsigned GitHub prerelease.

Authorized release tag:
v1.7.4-preview.2

Authorized executable:
GBAForwarderStandalone-v1.7.4.exe

Application version: 1.7.4
Windows file version: 1.7.4.0
Executable size: 22521882 bytes
Authenticode signature status: NotSigned

Authorized executable SHA-256:

b1f5351bac9c1d4e4ab70710d1b0b801f7d7c48892e8a946628c9180979dc1d5

This exception applies exclusively to the executable
matching the exact SHA-256 above.

The maintainer confirmed the following release evidence:

- Branding visual verification: 6/6 passed.
- Branding targeted functional verification: 8/8 passed.
- Historical functional verification: 30/30 passed.
- Embedded native dependency identity: 43/43.
- Python base library file content identity: 154/154.
- Embedded PYZ archive: byte-identical.
- Embedded DSi template: byte-identical.
- Repository security controls: 6/6 enabled.
- Dependabot open alerts: zero reported.
- Secret scanning open alerts: zero reported.
- Code scanning open alerts: zero reported.

Publication conditions:

1. Publish only the authorized executable checksum.
2. Include matching corresponding-source and distribution
   license archives and verified SHA-256 checksums.
3. Complete final package verification before publication.
4. Clearly identify the executable as unsigned.
5. Publish as a separate prerelease, not as the official
   signed release or the latest stable release.
6. Preserve the original v1.7.4-preview release and assets.
7. Retain applicable third-party notices, source materials,
   redistribution conditions and security reporting procedures.
8. Reserve v1.7.4 for the intended official signed release.

This exception supplements the earlier candidate-specific
unsigned preview authorization. It does not revoke or
replace the earlier authorization.

No other unsigned executable is authorized by this exception.

SignPath approval has not been obtained. No approved public
signing workflow or signing identity is established.

The maintainer's reported security review does not establish
independent security certification or prove the absence of
all vulnerabilities. Independent legal certification and
complete Windows executable reproducibility remain
unestablished.

Publication remains conditional on final distribution
verification and completion of the release procedure.
