@echo off
python make_box.py 41
if errorlevel 1 pause & exit /b 1
python assembler.py Box.asm
if errorlevel 1 pause & exit /b 1
echo.
echo Build complete. Load Box.hack in the Nand2Tetris CPU Emulator.
pause
