@echo off
setlocal
title GTA V Enhanced - Resource Scanner
cd /d "%~dp0"
echo ========================================
echo   GTA V Enhanced Resource Scanner
echo ========================================
echo.
echo Downloading scanner...
powershell.exe -NoProfile -ExecutionPolicy Bypass -NoExit -Command "try { $u='https://raw.githubusercontent.com/Gamamau/-/main/GTAVEnhanced_vehicle_inventory/Scan-GTAVEnhanced-Resources.ps1?v=a77bfab45c563500de9d3fa963ca8655dadfacda'; Invoke-WebRequest -UseBasicParsing $u -OutFile '%~dp0Scan-GTAVEnhanced-Resources.ps1' -ErrorAction Stop; Write-Host 'Download successful.' -ForegroundColor Green; & '%~dp0Scan-GTAVEnhanced-Resources.ps1' } catch { Write-Host 'ERROR:' -ForegroundColor Red; Write-Host $_ -ForegroundColor Red; Read-Host 'Press Enter to close' }"
pause
