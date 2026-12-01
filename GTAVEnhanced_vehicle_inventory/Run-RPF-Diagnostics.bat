@echo off
setlocal
set "SCRIPT=%~dp0Run-RPF-Diagnostics.ps1"
powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; Invoke-WebRequest -UseBasicParsing 'https://raw.githubusercontent.com/Gamamau/-/main/GTAVEnhanced_vehicle_inventory/Run-RPF-Diagnostics.ps1?v=da46358d86dd7580445a959de7aaf6ab0b37298f' -OutFile '%SCRIPT%'; if ($?) { & '%SCRIPT%' }"
if errorlevel 1 (
  echo.
  echo Diagnostic launcher failed.
  pause
)
