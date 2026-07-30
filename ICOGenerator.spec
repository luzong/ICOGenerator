# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_data_files

datas = [('ico_img.png', '.'), ('ico_ico.png', '.'), ('ico_ico.ico', '.')]
datas += collect_data_files('tkinterdnd2')


a = Analysis(
    ['ICOGenerator.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=['PIL', 'tkinterdnd2', 'PIL._tkinter_finder'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='ICOGenerator',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['ico_ico.ico'],
)
