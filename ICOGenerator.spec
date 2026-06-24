# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['ICOGenerator.py'],
    pathex=[],
    binaries=[],
    datas=[('ico_img.png', '.'), ('ico_ico.png', '.'), ('ico_ico.ico', '.')],
    hiddenimports=['PIL', 'tkinterdnd2'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['unittest,test,pydoc,email,http,xml,html,ctypes,distutils,site,lib2to3,pdb,doctest,ensurepip,venv,turtledemo,tkinter.test,tkinter.dnd'],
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
