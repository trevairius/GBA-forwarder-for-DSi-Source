@echo off
setlocal
cd /d "%~dp0"
py -3.13 Build-CI.py
set "RESULT=%ERRORLEVEL%"
if not "%RESULT%"=="0" echo Build failed. Review the output above. Python 3.13 x64 is required.
pause
exit /b %RESULT%
