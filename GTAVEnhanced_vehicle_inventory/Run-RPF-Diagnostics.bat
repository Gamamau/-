@echo off
setlocal
set "SCRIPT=%~dp0Run-RPF-Diagnostics.ps1"
powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; Invoke-WebRequest -UseBasicParsing 'https://raw.githubusercontent.com/Gamamau/-/main/GTAVEnhanced_vehicle_inventory/Run-RPF-Diagnostics.ps1?v=a3e90f631911164e333cc7b1bb1c8441291fe3f6' -OutFile '%SCRIPT%'; if ($?) { & '%SCRIPT%' }"
if errorlevel 1 (
  echo.
  echo Diagnostic launcher failed.
  pause
)
