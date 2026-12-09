# Third-party notices — source edition

Original application: GPL-3.0-or-later. Modified NTR Forwarder: https://github.com/RocketRobz/NTR_Forwarder, commit `722da5cf839ed19b784135d0ed88a805ceff316a`. Preserve upstream copyright notices, COPYING, GPL-3 and MPL-2.0 texts, and individual source headers. See the template LICENSING-AUDIT.md for observed GPL, BSD, MIT, zlib and MPL terms and unresolved provenance questions. Maintainer reports upstream permission for modification and GPLv3 source redistribution; exact terms and grantor authority have not been independently reviewed. No blanket relicensing of third-party code.

The compiled DSi template includes linked SDK components. SDK source materials and collected license notices are supplied in the companion archives. Windows executable dependencies are not supplied as an installed runtime in this source edition. See SOURCE-AVAILABILITY.md and requirements-build.txt for references. The following historical inventory concerns private binary builds only; it is not a final distribution notice bundle.



The following materials have been collected for
private redistribution review.

### Windows application

- CPython 3.13.17
- Pillow 13.0.0
- PyInstaller 6.22.3
- tkinterdnd2 0.7.0
- TkDND 2.10.3 and 2.9.4
- Tcl/Tk 8.6.15
- OpenSSL 3.5.9
- Expat 2.8.5
- libffi 3.4.4
- mpdecimal 4.0.0
- CPython XZ 5.2.5
- zlib 1.3.1
- FreeType 2.14.3
- setuptools 84.2.1 and included vendored components

Pillow's additional native component notices
are retained in the collected Pillow license.

Microsoft redistribution permission is reported by the maintainer; original terms have not been independently reviewed.

### DSi forwarder template and SDK

Collected source references include:

- NTR Forwarder upstream source and local patch
- devkitARM r65
- GCC 14.2.0
- Newlib 4.4.0.20231231
- devkitarm-crtls v1.2.6
- devkitarm-rules v1.5.1
- libnds v1.8.3
- libfat v1.1.5
- maxmod v1.0.13

GCC runtime licensing texts, Newlib licensing
documents, historical build scripts, dependency
source archives and startup licensing evidence
have been collected.

Eleven startup file comparisons matched the
installed legacy SDK.

Six inspected startup source files explicitly
identify MPL 2.0.

Exact linked-code correspondence and applicable
license obligations remain subject to review.

### Distribution status

This inventory supplements existing notices.
It does not replace complete original license
texts or establish redistribution clearance.

The v1.7.4 distribution license and corresponding-source packages were originally prepared privately and are now included as companion archives in the source edition. The maintainer reports positive Microsoft redistribution clarification; exact terms have not been independently reviewed. The maintainer has completed the preparation-stage redistribution review and authorized template publication. Applicable notices, source obligations and licensing compatibility remain relevant to distribution. Official Windows executable publication remains subject to final release approval.

## Runtime source review

The ARM7 and ARM9 linker maps identify 40 and 250
unique archive object references, respectively.

These references may include discarded sections.

The clean and embedded DSi template binaries have
matching SHA256 checksums.

All 25 referenced libsysbase object names have
matching C source filenames represented in the
collected Newlib patch.

The Newlib source archive, devkitARM r65 build
scripts, patch, dependency sources and runtime
license notices have been collected.

Exact source-to-object correspondence and applicable
runtime license exceptions remain subject to review.

## v1.7.4 review

The maintainer reports that Microsoft confirmed redistribution of the bundled runtime DLLs in the standalone executable through public GitHub releases alongside GPL-3.0-or-later application code, with no additional requirements; upstream permission covers modification, GPLv3 source redistribution, compiled template redistribution, bundling and public GitHub distribution; devkitPro gave the go-ahead. Original responses and grantor authority have not been independently reviewed. Applicable third-party terms remain in force.

Declared dependency versions are unchanged. The prior inventory comparison reported no added or removed named archive entries; this does not establish binary identity or exact internal versions.

## Included template and companion materials

The included DSi template matches the independently reproduced 368640-byte template.

The distribution directory contains the verified corresponding-source and distribution-license archives, including collected GCC runtime, Newlib, libnds, libfat, Maxmod and startup licensing materials.

All original notices, applicable exceptions and third-party license conditions remain in force.

The historical inventory and earlier review statements above are retained for provenance. Official Windows executable publication remains a separate approval and signing process.


## Subsequent branding dependency verification

The subsequent unsigned branding executable was compared
with the original verified unsigned reference executable.

Original reference SHA256:
2c2326cd0b13309016ed96a050fd60c35fcf63f42a372ef87e1b119d28c76f56

Branding candidate SHA256:
b1f5351bac9c1d4e4ab70710d1b0b801f7d7c48892e8a946628c9180979dc1d5

Comparison results:

- Outer archive entries: 1106 in each executable.
- Added or removed outer archive entries: zero.
- Identical extracted outer entries: 1104.
- Native dependency binary identity: 43/43.
- Python base library file content identity: 154/154.
- Embedded PYZ archive: byte-identical.
- Embedded DSi template: byte-identical.
- Replacement Forwarder.ico: verified.

The two changed extracted outer entries are Forwarder.ico
and base_library.zip. The base library contains identical
file contents, with different ZIP entry ordering.

No new third-party dependency components were identified
within the inspected embedded archive inventory.

The existing dependency source materials and license
notices are retained for the branding candidate.

The original unsigned preview was publicly released.
The subsequent branding candidate remains subject to
separate publication approval.

These comparisons do not establish complete executable
reproducibility, independent security certification or
independent legal clearance.
