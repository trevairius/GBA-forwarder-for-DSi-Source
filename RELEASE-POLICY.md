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
