# GBA Forwarder Generator v1.7.4 — source edition

Independent Windows utility for creating GBA game shortcuts for Nintendo DSi systems already configured with HiyaCFW. This source edition includes the verified compiled DSi template but excludes the standalone Windows executable. No signed release is available.

## Requirements
Windows x64, a FAT32 SD card with working HiyaCFW SDNAND, GBARunner2 and nds-bootstrap, and game files you are authorized to use. Back up the SD card before installing titles. The standalone executable does not require Python; building from source requires Python 3.13 x64.

## Usage
1. Insert the SD card and select its drive in the application.
2. Select the GBA games detected on the card. Review the banner title and game ID.
3. Optionally drop or browse for authorized artwork; otherwise the neutral icon is used. Preview the banner or Forwarder Preview.
4. Generate forwarders, safely eject the card, and install the generated titles using your existing SDNAND title manager. Do not install to physical NAND. Follow the title manager's own instructions.
5. Launch the installed title from HiyaCFW. Game compatibility depends on the separately installed runner.

No bundled external game catalog or remote artwork downloads. A limited built-in game identification table is included. Optional local catalog import is supported in Settings. No commercial ROMs or BIOS files are supplied as separate files. Nintendo and its product names are trademarks of their respective owners; this project is not affiliated with or endorsed by Nintendo.

## Build and status
Download or clone this repository and run Build-EXE.cmd using Python 3.13 x64. The verified GBA-Template.nds is included. Independent template reconstruction is optional; see [BUILD.md](BUILD.md). The maintainer reconstructed the exact DSi template and built the Windows application from a fresh public source checkout. Local, cloud and independent builds each passed ten functional tests (30/30 combined). See [BUILD-VERIFICATION.md](BUILD-VERIFICATION.md) for results and limitations.

Original application code: GPL-3.0-or-later (LICENSE and LICENSING.md). The modified template retains upstream terms and notices. See THIRD-PARTY-NOTICES.md and SOURCE-AVAILABILITY.md. Official Windows executable distribution remains pending signing and release approval.

## Build inputs and distribution materials

The included GBA-Template.nds is 368640 bytes.

SHA-256:

    e94d352a639bc16b546155c5a2231fd0372ec8dcc4ca4d13dd486fb0fb8a2663

Companion materials:

- [Corresponding-source archive](distribution/GBA-Forwarder-Generator-v1.7.4-Corresponding-Source.zip)
- [Distribution licenses](distribution/GBA-Forwarder-Generator-v1.7.4-Distribution-Licenses.zip)
- [Archive checksums](distribution/SHA256SUMS.txt)

The archives preserve the previously verified preparation records. See SOURCE-AVAILABILITY.md for their scope and qualifications.
