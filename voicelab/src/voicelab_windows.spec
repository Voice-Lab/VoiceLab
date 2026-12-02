# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path

from PyInstaller.utils.hooks import collect_data_files

source_dir = Path(SPECPATH).resolve()
project_dir = source_dir.parents[1]
package_dir = source_dir / "Voicelab"
icon = package_dir / "favicon.ico"

a = Analysis(
    [str(package_dir / "voicelab_script.py")],
    pathex=[str(project_dir)],
    datas=collect_data_files("librosa") + [(str(icon), "voicelab/src/Voicelab")],
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="VoiceLab",
    console=False,
    icon=str(icon),
)
