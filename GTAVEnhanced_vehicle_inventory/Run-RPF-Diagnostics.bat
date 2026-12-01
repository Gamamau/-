@echo off
setlocal
set "SCRIPT=%~dp0Run-RPF-Diagnostics.ps1"
powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; Invoke-WebRequest -UseBasicParsing 'https://raw.githubusercontent.com/Gamamau/-/main/GTAVEnhanced_vehicle_inventory/Run-RPF-Diagnostics.ps1?v=025999cd54187d0e1844be7b2f722214bd09e13f' -OutFile '%SCRIPT%'; if ($?) { & '%SCRIPT%' }"
if errorlevel 1 (
  echo.
  echo Diagnostic launcher failed.
  pause
)
