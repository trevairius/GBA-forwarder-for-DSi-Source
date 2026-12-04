# Build instructions — v1.7.4 source edition

## 1. Reconstruct the DSi template
Change to `template/Template-Source-v1.7.3` in devkitPro MSYS2. See SOURCE-AVAILABILITY.md for pinned dependency references. The directory name is historical; the template is unchanged in v1.7.4.

Prepare a legacy devkitARM r65 installation (GCC 14.2.0, Newlib 4.4.0.20231231) and matching SDK libraries using the dependency version records and source materials. In devkitPro MSYS2, adjust the following example paths to your installation, then change to the template source directory:

```sh
export DEVKITPRO=/path/to/legacy/opt/devkitpro
export DEVKITARM="$DEVKITPRO/devkitARM"
export LIBNDS="$DEVKITPRO/libnds"
export PATH="$DEVKITARM/bin:/opt/devkitpro/tools/bin:$PATH"
make clean
make -j1 DEVKITPRO="$DEVKITPRO" DEVKITARM="$DEVKITARM" LIBNDS="$LIBNDS"
sha256sum sdcard.nds
```

Use ndstool 2.3.1. Expected template SHA256: `e94d352a639bc16b546155c5a2231fd0372ec8dcc4ca4d13dd486fb0fb8a2663`. The maintainer previously reproduced this template; reconstruction from the final source archive has not been independently tested. The example assumes the legacy SDK is already installed; it is not a complete SDK installation guide.


Only if the SHA-256 matches the expected value, copy `sdcard.nds` to `GBA-Template.nds` at the repository root. The unchanged build driver rejects missing or mismatched inputs. Do not bypass the hash check.

## 2. Build Windows application
On Windows x64 install Python 3.13 (tested 3.13.17). Run `Build-EXE.cmd` from the repository root. The driver checks input hashes, recreates `.build-venv`, installs hash-locked dependencies, checks dependencies and syntax, and creates an unsigned executable and SHA-256 sidecar in `dist/`. Internet access is needed for dependencies. Keep generated binaries local.

Private local and cloud builds passed maintainer-reported tests. This source-only checkout and SDK reconstruction have not been independently tested. Windows byte-for-byte reproducibility is not established. No public executable workflow is included.
