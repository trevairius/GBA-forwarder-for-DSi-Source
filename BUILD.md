# Build instructions - v1.7.4 source edition

## 1. Build environment

This source edition includes the verified compiled DSi template but excludes the standalone Windows executable. The maintainer reconstructed the template in an isolated SDK and built and tested the application from a fresh public checkout. See SOURCE-AVAILABILITY.md for dependency sources and BUILD-VERIFICATION.md for results.

For a normal Windows application build, use the included GBA-Template.nds and proceed directly to section 6.

Sections 2 through 5 describe optional independent DSi template reconstruction. The Windows application build does not require an installed DSi SDK when the verified template is present.

## 2. DSi SDK requirements

| Component | Tested version |
|---|---|
| devkitARM | r65 |
| GCC | 14.2.0 |
| Newlib | 4.4.0.20231231 |
| devkitarm-rules | v1.5.1 |
| devkitarm-crtls | v1.2.6 |
| libnds | v1.8.3 |
| libfat | v1.1.5 |
| Maxmod | v1.0.13 |
| general-tools | 1.4.4 |
| ndstool | 2.3.1 |
| grit package | 0.10.0-1 |
| mmutil | 1.10.1 |

Pinned source revisions (repositories under https://github.com/devkitPro/):

| Repository | Commit |
|---|---|
| buildscripts | 72ca8f813fded3d456b67132a0a8433c4a1fee80 |
| devkitarm-rules | ab0f5c46edaf0d3e7d582bf0e66430dbde92a902 |
| devkitarm-crtls | 9788af74f0f3cfd903cffdc903d514fc073a0f95 |
| libnds | 04ff07cd2ac0f3f0c13adc7d54fd2c5b850341d8 |
| libfat | fef8efe371e97b5b2281c6a8f6e4ba6c46f7dd12 |
| maxmod | 0cd8a5d998828db406a9cef8944b8237a544178f |

Internal version numbers can differ from release tags. The grit executable reported 0.9.2 despite package version 0.10.0-1.

### Historical compiler provenance

The historical Windows r65-1 compiler package came from a third-party archive. Its observed SHA-256 was:

    0541e21f43fc91e6702c91a9b066eab93c4b8f29d8310df39ec9621db6f22739

All 1580 regular extracted package files matched the maintainer's existing installation. This establishes consistency, not authenticity. The maintainer subsequently reported that devkitPro confirmed the identity of the exact historical compiler package. Supporting correspondence is retained privately. Independent cryptographic signature verification was not performed, and the compiler was not rebuilt from source.

## 3. Select the isolated SDK

In devkitPro MSYS2, adjust these example paths:

```sh
export DEVKITPRO=/path/to/isolated/opt/devkitpro
export DEVKITARM="$DEVKITPRO/devkitARM"
export LIBNDS="$DEVKITPRO/libnds"
export PATH="$DEVKITARM/bin:$DEVKITPRO/tools/bin:/usr/bin:/bin"
unset DESTDIR GCC_EXEC_PREFIX COMPILER_PATH LIBRARY_PATH CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH
hash -r
arm-none-eabi-gcc --version
```

Verify compiler, host utility and library resolution. Install the matching SDK libraries before building the template. See [SDK-RECONSTRUCTION.md](SDK-RECONSTRUCTION.md) for the detailed manual SDK reconstruction procedure and remaining limitations.

## 4. Reproduce the libnds ARM9 archive ordering

The initial independently compiled archive had a different member order. In the tested layout, two member moves and index regeneration resolved the template discrepancy. Apply only to a dedicated reconstruction SDK after confirming the members exist. If the archive already matches libnds9-member-order.txt, skip the correction. Use a Windows-compatible absolute path for the native archiver:

```sh
archive=$(cygpath -aw "$LIBNDS/lib/libnds9.a")
arm-none-eabi-ar mb sprite.o "$archive" sprite_alloc.o
arm-none-eabi-ar mb IntrWait.o "$archive" cpu_clock.o
arm-none-eabi-ar s "$archive"
arm-none-eabi-ar t "$archive"
```

All 62 independently compiled archive members retained their hashes after reordering. No legacy compiled objects were substituted. The corrected archive produced an exact template match; the archive itself need not match the historical archive byte-for-byte.

## 5. Reconstruct the DSi template

From the repository root:

```sh
cd template/Template-Source-v1.7.3
make -j1 clean DEVKITPRO="$DEVKITPRO" DEVKITARM="$DEVKITARM" LIBNDS="$LIBNDS"
make -j1 DEVKITPRO="$DEVKITPRO" DEVKITARM="$DEVKITARM" LIBNDS="$LIBNDS"
sha256sum sdcard.nds
```

The directory name is historical; the template is unchanged in v1.7.4. Use ndstool 2.3.1. Expected size: 368640 bytes. Expected SHA-256:

    e94d352a639bc16b546155c5a2231fd0372ec8dcc4ca4d13dd486fb0fb8a2663

The maintainer reproduced this checksum and confirmed zero differing bytes. Only if the checksum matches, copy the template to the repository root:

```sh
cp sdcard.nds ../../GBA-Template.nds
```

Do not bypass the hash check.

## 6. Build the Windows application

Use Windows x64 and Python 3.13 (tested 3.13.17). Run `Build-EXE.cmd` from the repository root, or invoke `py -3.13 Build-CI.py` with the intended Python installation.

The driver verifies input hashes, recreates `.build-venv`, installs hash-locked dependencies, checks dependency consistency and syntax, and packages the application using PyInstaller. Internet access is needed for dependencies.

Expected outputs:

- `dist/GBAForwarderStandalone-v1.7.4.exe`
- `dist/GBAForwarderStandalone-v1.7.4.sha256`

Verify the executable against its sidecar. Keep generated binaries local unless authorized for distribution.

## 7. Verification status

The maintainer completed isolated SDK reconstruction, exact template reproduction, Windows compilation from a fresh public checkout, artifact integrity verification and ten functional tests on each of three builds, including physical DSi launches with and without custom artwork.

See BUILD-VERIFICATION.md. Windows executable byte-for-byte reproducibility has not been established. No public executable workflow is included in this source edition. Signing and release authorization are separate processes.
