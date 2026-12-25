@echo off
setlocal
cd /d "%~dp0"
echo Stop both Nightwatch servers before importing. Select the OLD Phase 1 cyber-saas folder.
python import_pilot.py
if errorlevel 1 echo Import did not finish. Keep your old folder and check the message above.
pause
