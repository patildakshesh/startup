@echo off
setlocal
cd /d "%~dp0"
echo Install Nightwatch Client in your local Programs folder and Start menu?
echo This pilot is unsigned. It runs only while open. No service will be installed.
choice /c YN
if errorlevel 2 exit /b 0
set "DEST=%LOCALAPPDATA%\Programs\Nightwatch"
if not exist "%DEST%" mkdir "%DEST%"
copy /y "dist\NightwatchClient.exe" "%DEST%\NightwatchClient.exe" >nul
if errorlevel 1 goto failed
powershell.exe -NoProfile -Command "$w=New-Object -ComObject WScript.Shell; $s=$w.CreateShortcut((Join-Path ([Environment]::GetFolderPath('Programs')) 'Nightwatch Client.lnk')); $s.TargetPath=Join-Path $env:DEST 'NightwatchClient.exe'; $s.Save()"
if errorlevel 1 goto failed
start "" "%DEST%\NightwatchClient.exe"
exit /b 0
:failed
echo Could not install the client. Close any running copy and check folder permissions.
pause
exit /b 1
