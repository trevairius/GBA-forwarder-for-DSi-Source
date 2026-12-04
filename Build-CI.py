"""Build the unsigned Windows application with an isolated Python 3.13 environment."""
import hashlib
import json
import os
from pathlib import Path
import struct
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)

def run(*args):
    subprocess.run([str(a) for a in args], check=True)

def main():
    if sys.platform != "win32" or sys.version_info[:2] != (3, 13) or struct.calcsize("P") != 8:
        raise SystemExit("Windows x64 and Python 3.13 are required.")
    for name, expected in json.loads((ROOT / "build-inputs.json").read_text()).items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected.lower():
            raise SystemExit(f"Input hash mismatch: {name}")
    # Recreate only the dedicated build environment, not any system Python.
    env = ROOT / ".build-venv"
    run(sys.executable, "-m", "venv", "--clear", env)
    python = env / "Scripts" / "python.exe"
    run(python, "-c", "import sys; assert sys.version_info[:2] == (3,13)")
    run(python, "-m", "pip", "--isolated", "install", "--index-url", "https://pypi.org/simple", "--require-hashes", "--only-binary=:all:", "--no-deps", "-r", "requirements-build.txt")
    run(python, "-m", "pip", "check")
    run(python, "-m", "py_compile", "GBAForwarderStandalone.py", "game_database.py")
    name = "GBAForwarderStandalone-v1.7.4"
    exe = ROOT / "dist" / (name + ".exe")
    sidecar = exe.with_suffix(".sha256")
    exe.unlink(missing_ok=True)
    sidecar.unlink(missing_ok=True)
    run(python, "-m", "PyInstaller", "--clean", "--noconfirm", "--noupx", "--onefile", "--windowed", "--name", name, "--version-file", "version-info.txt", "--icon", "Forwarder.ico", "--add-data", "Forwarder.ico;.", "--add-data", "GBA-Template.nds;.", "--collect-all", "tkinterdnd2", "GBAForwarderStandalone.py")
    digest = hashlib.sha256(exe.read_bytes()).hexdigest()
    sidecar.write_text(f"{digest}  {exe.name}\n", encoding="ascii")
    print(f"Unsigned build SHA-256: {digest}")

if __name__ == "__main__":
    main()
