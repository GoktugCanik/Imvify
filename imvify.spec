# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path

weights_dir = Path(SPECPATH) / "engine" / "weights"
weight_datas = [(str(p), "engine/weights") for p in weights_dir.glob("*.pth")]

a = Analysis(
    ["main.py"],
    pathex=[],
    binaries=[],
    datas=weight_datas,
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="IMVIFY",
    console=False,
    upx=True,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    upx=True,
    name="IMVIFY",
)