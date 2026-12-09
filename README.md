# GBA Forwarder Generator v1.7.4 — source edition

<!-- PUBLIC-DOWNLOAD-V1.7.4 -->

## Download for Windows

[![Download for Windows](https://img.shields.io/badge/Windows-Download%20v1.7.4-22863a?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/trevairius/GBA-forwarder-for-DSi-Source/releases/download/v1.7.4-preview.2/GBAForwarderStandalone-v1.7.4.exe)

![Release status](https://img.shields.io/badge/Release-Unsigned%20Branding%20Preview-yellow?style=flat-square)

<p align="center">
  <img src="./GBA-Forwarder-GitHub-Banner.png" alt="GBA Forwarder Generator v1.7.4 — Application and Nintendo DSi showcase" width="100%">
</p>

**Standalone Windows application - v1.7.4 (64-bit), Branding Update**

No Python installation, application installation or manual compilation required.

- [Direct executable download](https://github.com/trevairius/GBA-forwarder-for-DSi-Source/releases/download/v1.7.4-preview.2/GBAForwarderStandalone-v1.7.4.exe)
- [Release notes and all downloadable assets](https://github.com/trevairius/GBA-forwarder-for-DSi-Source/releases/tag/v1.7.4-preview.2)
- [SHA-256 checksums](https://github.com/trevairius/GBA-forwarder-for-DSi-Source/releases/download/v1.7.4-preview.2/SHA256SUMS.txt)
- [Original unsigned preview (historical release)](https://github.com/trevairius/GBA-forwarder-for-DSi-Source/releases/tag/v1.7.4-preview)

> [!WARNING]
> This branding preview (v1.7.4-preview.2) is unsigned. Windows may display security warnings. Do not disable antivirus protection or Smart App Control. The official signed release remains pending.

<!-- END-PUBLIC-DOWNLOAD-V1.7.4 -->


Independent Windows utility for creating GBA game shortcuts for Nintendo DSi systems already configured with HiyaCFW. This source edition includes the verified compiled DSi template. The standalone Windows executable is available separately through GitHub Releases as the unsigned v1.7.4 branding preview (v1.7.4-preview.2). The executable is not included in the source tree. The official signed release remains pending.

## Requirements
Windows x64, a FAT32 SD card with working HiyaCFW SDNAND, GBARunner2 and nds-bootstrap, and game files you are authorized to use. Back up the SD card before installing titles. The standalone executable does not require Python; building from source requires Python 3.13 x64.

## Usage
1. Insert the SD card and select its drive in the application.
2. Select the GBA games detected on the card. Review the banner title and game ID.
3. Optionally drop or browse for authorized artwork; otherwise the refreshed default GBA artwork is used. Preview the banner or Forwarder Preview.
4. Generate forwarders, safely eject the card, and install the generated titles using your existing SDNAND title manager. Do not install to physical NAND. Follow the title manager's own instructions.
5. Launch the installed title from HiyaCFW. Game compatibility depends on the separately installed runner.

No bundled external game catalog or remote artwork downloads. A limited built-in game identification table is included. Optional local catalog import is supported in Settings. No commercial ROMs or BIOS files are supplied as separate files. Nintendo and its product names are trademarks of their respective owners; this project is not affiliated with or endorsed by Nintendo.

## Build and status
Download or clone this repository and run Build-EXE.cmd using Python 3.13 x64. The verified GBA-Template.nds is included. Independent template reconstruction is optional; see [BUILD.md](BUILD.md). The maintainer reconstructed the exact DSi template and built the Windows application from a fresh public source checkout. Local, cloud and independent builds each passed ten functional tests (30/30 combined). The branding update additionally passed 6 visual and 8 functional verification checks (14/14). The published branding payloads passed 3/3 SHA-256 checks and the companion archives passed 240/240 internal checksum checks. See [BUILD-VERIFICATION.md](BUILD-VERIFICATION.md) for results and limitations.

Original application code: GPL-3.0-or-later (LICENSE and LICENSING.md). The modified template retains upstream terms and notices. See THIRD-PARTY-NOTICES.md and SOURCE-AVAILABILITY.md. The unsigned branding preview has been published under v1.7.4-preview.2. The official signed Windows release remains pending.

## Build inputs and distribution materials

The included GBA-Template.nds is 368640 bytes.

SHA-256:

    e94d352a639bc16b546155c5a2231fd0372ec8dcc4ca4d13dd486fb0fb8a2663

Companion materials:

- [Corresponding-source archive](distribution/v1.7.4-preview.2/GBA-Forwarder-Generator-v1.7.4-Corresponding-Source.zip)
- [Distribution licenses](distribution/v1.7.4-preview.2/GBA-Forwarder-Generator-v1.7.4-Distribution-Licenses.zip)
- [Archive checksums](distribution/v1.7.4-preview.2/SHA256SUMS.txt)

The archives correspond to the published branding preview and preserve the verified preparation records, including historical documentation snapshots. See SOURCE-AVAILABILITY.md for their scope and qualifications.
