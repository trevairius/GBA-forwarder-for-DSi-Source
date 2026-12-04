# SDK reconstruction — v1.7.4

This is a maintainer reconstruction record and manual guide, not a certified or automatically tested bootstrap script. The historical compiler is a prebuilt package, not a compiler built from source. The maintainer reports that devkitPro subsequently confirmed the identity of the exact historical compiler package. Do not use an unauthenticated toolchain for a trusted release. See BUILD.md and BUILD-VERIFICATION.md.

## 1. Inputs and isolation

Use devkitPro MSYS2 on Windows x64, with Git, make, bsdtar, tar, bzip2, sha256sum, GnuPG and cygpath. Work in new directories outside the public checkout. Do not overwrite the installed SDK. Obtain authenticated packages through trusted channels before executing their contents. The historical reconstruction used the following package from a third-party archive; its observed hash is recorded below. The maintainer reports subsequent package identity confirmation by devkitPro:

- devkitARM-r65-1-windows_x86_64.pkg.tar.zst: `0541e21f43fc91e6702c91a9b066eab93c4b8f29d8310df39ec9621db6f22739`.
- Historical archive location: https://wii.leseratte10.de/devkitPro/devkitARM/r65%20%282024-08-30%29/ (third-party archive; package identity subsequently confirmed by devkitPro according to the maintainer).
- GCC 14.2.0, Newlib 4.4.0.20231231. All 1580 regular compiler package files matched the previous installation.

Set paths to fresh directories (examples; adjust before use):

```sh
export SDKROOT=/c/build/gba-sdk-r65
export SDKSOURCE=/c/build/gba-sdk-source
export DEVKITPRO="$SDKROOT/opt/devkitpro"
export DEVKITARM="$DEVKITPRO/devkitARM"
export LIBNDS="$DEVKITPRO/libnds"
mkdir -p "$SDKROOT" "$SDKSOURCE"
```

Inspect package paths with `bsdtar -tf` before extraction. Extract the authenticated compiler package into a temporary directory, then copy its `opt/devkitpro/devkitARM` directory into `$DEVKITPRO`. Do not copy legacy SDK libraries or startup objects. Keep package metadata and notices separately. Select the isolated tools:

```sh
export PATH="$DEVKITARM/bin:$DEVKITPRO/tools/bin:/usr/bin:/bin"
unset DESTDIR GCC_EXEC_PREFIX COMPILER_PATH LIBRARY_PATH CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH
hash -r
```

## 2. Pinned sources

Fetch each repository from `https://github.com/devkitPro/<repository>.git` at the exact revision below. For example, in a fresh directory use `git init`, `git remote add origin <url>`, `git fetch --depth=1 origin <commit>`, and `git checkout --detach FETCH_HEAD`. Check `git rev-parse HEAD` and `git status --porcelain` before building.

| Repository | Revision |
|---|---|
| buildscripts (r65) | 72ca8f813fded3d456b67132a0a8433c4a1fee80 |
| devkitarm-rules (v1.5.1) | ab0f5c46edaf0d3e7d582bf0e66430dbde92a902 |
| devkitarm-crtls (v1.2.6) | 9788af74f0f3cfd903cffdc903d514fc073a0f95 |
| libnds (v1.8.3) | 04ff07cd2ac0f3f0c13adc7d54fd2c5b850341d8 |
| libfat (v1.1.5) | fef8efe371e97b5b2281c6a8f6e4ba6c46f7dd12 |
| maxmod (v1.0.13) | 0cd8a5d998828db406a9cef8944b8237a544178f |

The buildscripts revision records compiler source provenance; it was not executed to rebuild GCC. Internal version numbers may differ from tags.

## 3. Host utilities

The tested cached packages and observed SHA-256 values were:

| Package | SHA-256 |
|---|---|
| general-tools-1.4.4-1-x86_64.pkg.tar.zst | a0fcea1a26c4f472c2ac98c409847dbec9d8e86ed82cd8b02131454f63d239f1 |
| ndstool-2.3.1-1-x86_64.pkg.tar.zst | a70ec4be66e0f83d0f072613354419f83829b8fe9685de0297ed7212da42a80f |
| grit-0.10.0-1-x86_64.pkg.tar.zst | f3478fd5650033d1b806b013ff18ce18e24a1ff327e62ca427007df897aa497b |
| mmutil-1.10.1-1-x86_64.pkg.tar.xz | 1132f29b46b32d791c395fb0be547a8dc9839f636df0385bd81697f2a926aa72 |

The maintainer verified all four detached signatures against the existing local devkitPro keyring (fingerprint BC26F752D25B92CE272E0F44F7FD5492264BB9D0); this was not independent external authentication of that key. Verify the signing key through a trusted channel and verify each package signature before extraction. Do not disable signature checking. Extract only the relevant package members into SDKROOT using bsdtar: `opt/devkitpro/tools/bin/bin2s.exe`, `ndstool.exe`, `grit.exe`, `mmutil.exe` respectively, and each package's `opt/devkitpro/licenses/<package-name>/COPYING` (package names general-tools, ndstool, grit, mmutil). Inspect the actual archive paths first. The grit executable reported 0.9.2 despite package version 0.10.0-1.

## 4. Build rules, startup and libraries

Run each stage separately and stop on any error. Use the pinned source directories, not the existing installed SDK. The rules and startup install targets use DESTDIR as a staging root; library install targets use the already isolated DEVKITPRO path, so DESTDIR must be empty for those targets.

```sh
cd "$SDKSOURCE/devkitarm-rules"
make -n install DESTDIR="$SDKROOT"
make -j1 install DESTDIR="$SDKROOT"

cd "$SDKSOURCE/devkitarm-crtls"
make clean
make -j1 all
make -j1 install DESTDIR="$SDKROOT"
```

For libnds, build release and debug ARM7/ARM9 libraries with the pinned Makefile, using explicit DEVKITPRO, DEVKITARM, LIBNDS and empty DESTDIR. Inspect the Makefile targets before running. The tested build produced `libnds-1.8.0.tar.bz2`; if the install target has not already extracted the package, extract its contents (include, lib, icon and license) into `$LIBNDS` using `bzip2 -cd libnds-1.8.0.tar.bz2 | tar -xf - -C "$LIBNDS"` after creating the destination and checking the archive listing.

The following is the reconstructed libnds build procedure:

```sh
cd "$SDKSOURCE/libnds"
make clean DEVKITPRO="$DEVKITPRO" DEVKITARM="$DEVKITARM" LIBNDS="$LIBNDS"
make -j1 install DEVKITPRO="$DEVKITPRO" DEVKITARM="$DEVKITARM" LIBNDS="$LIBNDS" DESTDIR=""
```

The pinned release tag is v1.8.3, while the internal package version is 1.8.0.

```sh
cd "$SDKSOURCE/libfat"
make -j1 nds-clean DEVKITPRO="$DEVKITPRO" DEVKITARM="$DEVKITARM" LIBNDS="$LIBNDS" DESTDIR=""
make -j1 nds-release DEVKITPRO="$DEVKITPRO" DEVKITARM="$DEVKITARM" LIBNDS="$LIBNDS" DESTDIR=""
make -j1 nds-install DEVKITPRO="$DEVKITPRO" DEVKITARM="$DEVKITARM" LIBNDS="$LIBNDS" DESTDIR=""

cd "$SDKSOURCE/maxmod"
make -j1 clean DEVKITPRO="$DEVKITPRO" DEVKITARM="$DEVKITARM" LIBNDS="$LIBNDS" DESTDIR=""
make -j1 ds7 ds9 DEVKITPRO="$DEVKITPRO" DEVKITARM="$DEVKITARM" LIBNDS="$LIBNDS" DESTDIR=""
make -j1 install-nds DEVKITPRO="$DEVKITPRO" DEVKITARM="$DEVKITARM" LIBNDS="$LIBNDS" DESTDIR=""
```

Verify compiler and utility paths with `command -v`, compiler version with `arm-none-eabi-gcc --version`, and runtime resolution with `arm-none-eabi-gcc -print-file-name=libgcc.a` and corresponding runtime library names. Check startup objects, linker scripts, specs, base_rules/base_tools/ds_rules, headers, licenses and the five libraries libnds7.a, libnds9.a, libfat.a, libmm7.a, libmm9.a under the isolated SDK. The tested SDK inventory contained 1713 regular files; this is an observed count, not a universal requirement.

## 5. Correct ARM9 archive order

Make a separate copy of the reconstructed SDK before modifying the archive. Reset the environment paths to that copy. The supplied `libnds9-member-order.txt` contains the exact 62-member sequence. Check names and uniqueness before extracting. If the archive already matches the supplied sequence, skip the member moves. Use `ar x` in empty directories, not shell redirection of `ar p` binary output. Preserve the archive and hash every extracted object before correction. For the tested member layout:

```sh
archive=$(cygpath -aw "$LIBNDS/lib/libnds9.a")
arm-none-eabi-ar mb sprite.o "$archive" sprite_alloc.o
arm-none-eabi-ar mb IntrWait.o "$archive" cpu_clock.o
arm-none-eabi-ar s "$archive"
arm-none-eabi-ar t "$archive" > actual-order.txt
```

Compare the complete order with the supplied reference (normalize CRLF only if needed). Extract the corrected archive into a different empty directory and compare every object's SHA-256 against the pre-correction inventory. All 62 must match. No legacy objects are needed. The corrected archive's observed SHA-256 was `d2278e6ebda928ffe1be8b0074be8f3cd608c714de9851963361ad4981755ed5`. Archive bytes need not be identical across environments if the final template matches.

## 6. Template and Windows build

Follow BUILD.md in a fresh public checkout. Build the template with the corrected isolated SDK, using serial make and ndstool 2.3.1. Verify `sdcard.nds` is 368640 bytes and SHA-256 is `e94d352a639bc16b546155c5a2231fd0372ec8dcc4ca4d13dd486fb0fb8a2663` before copying to the repository root. Preserve all three linker maps and inspect absolute LOAD references and required libraries. The maintainer observed zero external or unresolved absolute LOAD references; relative dependencies were not comprehensively audited. Hash the SDK before and after template compilation to detect changes.

Use Python 3.13.17 x64 and the existing hash-locked Windows build driver as described in BUILD.md. Do not bypass the input hash checks. Verify the generated checksum sidecar and perform functional testing. See BUILD-VERIFICATION.md for the maintainer's results. Windows byte-for-byte reproducibility, independent cryptographic verification of the historical compiler package and third-party certification remain unestablished. This guide is not release authorization.
