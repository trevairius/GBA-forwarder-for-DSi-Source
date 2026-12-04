# Template licensing audit — v1.7.3 (private draft)

Upstream: https://github.com/RocketRobz/NTR_Forwarder, reported commit 722da5cf839ed19b784135d0ed88a805ceff316a, SD_Card/sd. Preserve COPYING and all original headers. The modified main.cpp adds GBA launch support and removes startup splash/audio dependencies; Makefile packages replacement icon.bmp without NitroFS assets. Do not represent modified source as upstream original.

## Observed terms
- GPL-2.0-or-later: bootstub/bootstub.s; bootloader/arm9code/mpu_reset.s; bootloader/source/{boot.c,card.h,dldi_patcher.c,dldi_patcher.h,fat.c,fat.h,io_dldi.s,load_crt0.s}; arm9/source/nds_loader_arm9.{c,h}.
- GPL-3.0-or-later: arm9/include/ROMList.h; arm9/source/cheat.cpp and inifile.{cpp,h}.
- BSD-style: arm9/include/{cache,directory,fatcommon,partition,lock}.h; bootloader/source/{disc_io,io_dldi}.h. Retain full notices in binary distribution documentation.
- MIT: arm9/include/singleton.h; arm9/source/stringtool.{cpp,h}.
- zlib-style: arm7/source/main.c; arm9/source/ndsheaderbanner.h; arm9/source/lodepng.{cpp,h}.
- MPL-2.0: arm9/ds_arm9_hi.mem.

## Open issues — not cleared for publication
Files without explicit terms require upstream provenance/permission verification, including main.cpp, GIF/LZW, linker scripts and specs. Confirm overall GPL version compatibility, including MPL secondary-license conditions. Preserve original notices; do not assign a new license to third-party code. Linked libnds, libfat, maxmod and toolchain runtime/startup code need exact corresponding-source and license review. Confirm icon and Windows UI assets provenance, native Windows runtime notices and SignPath eligibility. The included GPL-3 and MPL texts supplement rather than replace COPYING. This is an inventory, not complete binary redistribution notices or legal clearance.

## Reproduction evidence
User reported matching automated build SHA-256 using legacy GCC 14.2.0 and ndstool 2.3.1. Independently matched uploaded sdcard-banner.nds and private application package template: e94d352a639bc16b546155c5a2231fd0372ec8dcc4ca4d13dd486fb0fb8a2663. Fresh SDK build not performed here. Compiler warnings remain. Removed only empty accidental .nds file from supplied source; no code changes.
