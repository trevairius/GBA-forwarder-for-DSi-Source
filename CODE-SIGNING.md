# Code signing policy (proposed)

The project intends to apply for SignPath Foundation signing after meeting its eligibility requirements. The maintainer reported preliminary positive eligibility feedback from SignPath. Formal application and approval remain pending. No signing service or certificate is currently configured. Only maintainers authorized by the project owner may approve releases. Sign only artifacts produced by a reviewed, protected release workflow from a tagged source revision. Require review of dependency and workflow changes, retain build logs and provenance, and publish checksums of final signed artifacts. Never store signing private keys in the repository. Report suspected compromise through the project security contact, suspend signing and investigate before resuming. Microsoft Smart App Control remediation of a prior unsigned binary is not a signature or endorsement. Final roles, contact and workflow must be approved before adoption.

## Unsigned preview clarification

A separately labeled unsigned v1.7.4 pre-release may
be distributed under the narrow exception defined in
RELEASE-POLICY.md.

This preview does not constitute SignPath approval,
a digitally signed release or authorization to sign
a locally uploaded executable.

All official signing requirements remain unchanged.
