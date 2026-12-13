@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    py -3 "%~dp0build-DZ-VL1.py"
) else (
    python "%~dp0build-DZ-VL1.py"
)
pause
