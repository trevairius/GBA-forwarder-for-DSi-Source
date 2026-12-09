# Artwork Provenance

Project: GBA Forwarder for DSi
Version: 1.7.4

## Application branding

Forwarder-icon.png and Forwarder.ico were created
with assistance from OpenAI ChatGPT specifically
for this project, as confirmed by the maintainer.

The artwork depicts a stylized handheld gaming
device and is not presented as official Nintendo
branding.

## Forwarder template icon

The template icon.bmp was generated using Python
and Pillow as a replacement for upstream artwork.

## Forwarder Preview

The Forwarder Preview is implemented using
programmatic drawing operations in Python and
Tkinter.

In v1.7.4 the preview was redesigned with an original slate layout, neutral selection border and simplified navigation. Nintendo-style status indicators, camera labels and HOME Menu decorations were removed. The dual-screen format, local photos and accent controls remain. It is a functional preview, not Nintendo firmware or an official Nintendo product.

## Generated artwork

Generic cartridge illustrations and fallback
artwork are generated or processed locally by
the application.

## User-provided artwork

Users may optionally supply their own game artwork
and preview photographs.

Users are responsible for ensuring that they have
appropriate rights to use and distribute any
artwork they supply.

The application does not automatically download
game cover artwork.

## Game identification metadata

The application uses ROM header information and
a limited built-in identification table containing
game titles and publisher names.

These names are used for identification and
compatibility purposes.

## Third-party trademarks

Nintendo, Nintendo DSi, Game Boy Advance,
Pokemon and other third-party names and marks
belong to their respective owners.

This project is independent and is not affiliated
with, sponsored by, or endorsed by Nintendo.

## Licensing scope

The approved GPL-3.0-or-later licensing of
original project materials does not grant rights
to third-party trademarks or copyrighted assets.

Third-party materials remain subject to their
respective licensing terms.

## Review limitations

Artwork creation history is based on maintainer
confirmation and project development records.

AI-assisted creation does not independently
establish copyright ownership or guarantee
non-infringement.

The maintainer confirmed all six artwork provenance statements and chose the redesign. The redesign reduces resemblance but does not establish independent rights clearance.


## Application branding update - 2026-12-08

The maintainer selected a replacement application
branding design depicting a stylized purple
handheld gaming device with a green display.

The replacement artwork was supplied by the
maintainer and prepared in PNG and Windows ICO
formats with assistance from OpenAI ChatGPT.

The maintainer confirmed that the replacement
artwork has appropriate usage and distribution
rights. This confirmation is maintainer-reported
and is not independent legal certification.

### Replacement artwork files

- Forwarder.ico
- Forwarder-icon.png

SHA-256 checksums:

- Forwarder.ico:
  ada74f153ea1e77ea1a4b54e12345818837c9409f53a3a475e5e9602abb880f5
- Forwarder-icon.png:
  5a3702444a8337dc3e3a08814d7929a9adf93588b49748f438541c67ef3487e2

The ICO is used for Windows executable branding,
the application window icon and neutral default
forwarder artwork.

The PNG is retained as a project branding asset.

The existing default artwork generation logic
remains unchanged. Newly generated forwarders
using neutral artwork may reflect the replacement
design. Existing installed forwarders are not
automatically modified.

The compiled DSi template, template icon.bmp,
application source code and game identification
metadata were not modified by this branding update.

The original application artwork and historical
verification records are retained in project
backups. Previously published release artifacts
are preserved.

The replacement artwork is not presented as
official Nintendo branding. Existing trademark,
licensing and review limitations remain applicable.

At the time of this record, the replacement
Windows executable has not yet been compiled
or functionally verified.


## Branding verification results

The replacement purple handheld artwork was compiled into
the standalone Windows application. The maintainer reported
six successful visual checks and eight successful targeted
functional regression checks, including physical DSi launches
with default and custom artwork.

The embedded Forwarder.ico matches the replacement artwork.
The embedded DSi template remains byte-identical to the
previously verified template.

These results do not constitute independent artwork rights
clearance or security certification.
