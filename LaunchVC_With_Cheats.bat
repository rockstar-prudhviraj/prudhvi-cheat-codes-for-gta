@echo off
cd /d "%~dp0"
where pythonw >nul 2>&1
if %errorlevel%==0 (
    start "" pythonw "%~dp0VC_Cheat_System.pyw"
) else (
    start "" "%LOCALAPPDATA%\Programs\Python\Python313\pythonw.exe" "%~dp0VC_Cheat_System.pyw"
)
start "" "%~dp0gta-vc.exe"
