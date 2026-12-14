"""Creates or removes the shortcuts that open the Jarvis tray.

Usage: python tray/install.py [--autostart | --no-autostart | --desktop-shortcut]
Run it with the Python that has PySide6 installed.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name("jarvis_tray.py")
PYTHONW = Path(sys.executable).with_name("pythonw.exe")


def quoted(value: object) -> str:
    return "'" + str(value).replace("'", "''") + "'"


def powershell(script: str) -> None:
    subprocess.run(["powershell", "-NoProfile", "-Command", script], check=True)


def link(folder: str) -> str:
    return f"$lnk = Join-Path ([Environment]::GetFolderPath('{folder}')) 'Jarvis.lnk'; "


def create(folder: str) -> None:
    powershell(link(folder) + "$s = (New-Object -ComObject WScript.Shell).CreateShortcut($lnk); "
               f"$s.TargetPath = {quoted(PYTHONW)}; $s.Arguments = {quoted(chr(34) + str(SCRIPT) + chr(34))}; "
               f"$s.WorkingDirectory = {quoted(SCRIPT.parent)}; $s.Save()")


def main() -> int:
    option = sys.argv[1] if len(sys.argv) > 1 else ""
    if option == "--autostart":
        create("Startup")
    elif option == "--desktop-shortcut":
        create("Desktop")
    elif option == "--no-autostart":
        powershell(link("Startup") + "Remove-Item $lnk -ErrorAction SilentlyContinue")
    else:
        print(__doc__)
        return 2
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
