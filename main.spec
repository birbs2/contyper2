# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['src/contyper/main.py'],
    pathex=['.'],
    binaries=[],
    datas=[
    ('src/contyper/assets/', 'src/contyper/assets'),
    ('src/contyper/presets', 'src/contyper/presets'),
    ('src/contyper/ct2.exe', 'src/contyper'),
    ('src/contyper/rs.json', 'src/contyper'),
    ('src/contyper/info.toml', 'src/contyper')
    ],
    hiddenimports=[],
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
    [],
    exclude_binaries=True,
    name='Ct2',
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
    icon='src\contyper\\assets\logo.png',
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='main',
)