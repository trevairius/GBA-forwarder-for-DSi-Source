# Security Policy

## Reporting vulnerabilities

The public project repository is:

https://github.com/trevairius/GBA-forwarder-for-DSi-Source

Submit vulnerability reports privately through the
repository's Security tab using GitHub Private
Vulnerability Reporting.

Please include:

- Application version.
- Steps to reproduce the vulnerability.
- Expected and actual behavior.
- Potential security impact.
- Relevant diagnostic information.

Do not include copyrighted ROMs, BIOS files,
credentials or personal information.

Do not publicly disclose sensitive vulnerability
details through ordinary GitHub issues.

## Repository security controls

On December 5, 2026, the maintainer confirmed that
the following public repository controls were enabled:

- Private vulnerability reporting.
- Dependency graph.
- Dependabot alerts.
- Dependabot security updates.
- Secret scanning.
- Push protection.

The maintainer reported no open Dependabot alerts,
secret scanning alerts or private vulnerability
reports at the time of review.

These results are point-in-time observations and
do not establish that the application or its
dependencies are free of vulnerabilities.

## Release verification

Download project releases from:

https://github.com/trevairius/GBA-forwarder-for-DSi-Source/releases

Verify published SHA256 checksums and digital
signatures when available.

Unsigned previews may display Windows security
warnings because they lack a digital signature.

Do not disable Smart App Control or antivirus
protection to run the application.

## Current signing status

Version 1.7.4 is currently unsigned.

A clearly labeled unsigned preview may be distributed
under the exception described in RELEASE-POLICY.md,
subject to final maintainer authorization.

Microsoft remediation of an earlier v1.6.7
binary does not cover this build or constitute
endorsement or security certification.

The maintainer reported successful functional
testing of the local and private cloud builds,
independent compilation and a successful build
from a fresh public source download.

Functional testing does not establish that
the application is free of vulnerabilities.

## Maintainer responsibilities

The maintainer is responsible for reviewing
security reports, investigating affected releases
and coordinating appropriate remediation.

Release and signing approval procedures are
described in RELEASE-POLICY.md.

## Current project status

The source repository is public.

Private vulnerability reporting has been enabled
and confirmed by the maintainer.

Official signed Windows distribution remains
subject to signing provider approval, protected
workflow configuration and final verification.


## Subsequent branding candidate verification

The subsequent v1.7.4 branding candidate completed an
isolated Windows build and maintainer-reported visual
and targeted functional verification (14/14).

The embedded dependency comparison established:

- Native binary byte identity: 43/43.
- Python base library file content identity: 154/154.
- Embedded PYZ archive byte identity.
- Embedded DSi template byte identity.
- No added or removed outer archive entries.

The replacement artwork is the intended embedded asset
change. The base library ZIP entry ordering also differs.

These comparisons do not establish complete executable
reproducibility, independent malware analysis or security
certification.

The candidate remains unsigned and requires separate
authorization under RELEASE-POLICY.md before publication.

Review current repository security alerts before approving
any subsequent release. Previously reported alert status
is historical and must not be treated as a current scan.

The SignPath Foundation application was submitted but
was not approved at this time. Official signing remains
pending.
