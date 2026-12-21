@echo off
rem Bangun PixelBeatWA.exe di Windows (butuh Python 3.9+).
rem Jalankan dari folder launcher ini.
python -m pip install --upgrade pyinstaller
python -m PyInstaller --onefile --name PixelBeatWA pixelbeat_launcher.py
echo.
echo Hasil: dist\PixelBeatWA.exe
pause
