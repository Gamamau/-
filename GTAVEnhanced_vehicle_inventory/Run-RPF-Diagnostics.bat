@echo off
setlocal
set "SCRIPT=%~dp0Run-RPF-Diagnostics.ps1"
powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; Invoke-WebRequest -UseBasicParsing 'https://raw.githubusercontent.com/Gamamau/-/main/GTAVEnhanced_vehicle_inventory/Run-RPF-Diagnostics.ps1?v=b8993465f30daaf0b75b8f8d5f30809ca8629a0e' -OutFile '%SCRIPT%'; if ($?) { & '%SCRIPT%' }"
if errorlevel 1 (
  echo.
  echo Diagnostic launcher failed.
  pause
)
