@echo off
setlocal
set "SCRIPT=%~dp0Run-RPF-Diagnostics.ps1"
powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; Invoke-WebRequest -UseBasicParsing 'https://raw.githubusercontent.com/Gamamau/-/main/GTAVEnhanced_vehicle_inventory/Run-RPF-Diagnostics.ps1?v=c24593b70839a2c7eb11cb82fc77af085533581a' -OutFile '%SCRIPT%'; if ($?) { & '%SCRIPT%' }"
if errorlevel 1 (
  echo.
  echo Diagnostic launcher failed.
  pause
)
