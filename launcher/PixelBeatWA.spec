# PyInstaller spec — bangun di Windows: pyinstaller PixelBeatWA.spec
a = Analysis(['pixelbeat_launcher.py'], pathex=[], binaries=[], datas=[],
             hiddenimports=[], hookspath=[], runtime_hooks=[], excludes=[])
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, a.binaries, a.datas, [], name='PixelBeatWA',
          debug=False, strip=False, upx=True, console=True)
