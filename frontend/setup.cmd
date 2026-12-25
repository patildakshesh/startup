@echo off
cd /d "%~dp0"
call npm ci && node verify.mjs
pause
