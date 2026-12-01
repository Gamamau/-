@echo off
setlocal
title GTA V Enhanced - Resource Scanner
cd /d "%~dp0"
echo ========================================
echo   GTA V Enhanced Resource Scanner
echo ========================================
echo.
echo Downloading scanner...
powershell.exe -NoProfile -ExecutionPolicy Bypass -NoExit -Command "try { $u='https://raw.githubusercontent.com/Gamamau/-/main/GTAVEnhanced_vehicle_inventory/Scan-GTAVEnhanced-Resources.ps1?v=b4c9fdbfc9aff7fafa42d89ca05bf4f41145a12b'; Invoke-WebRequest -UseBasicParsing $u -OutFile '%~dp0Scan-GTAVEnhanced-Resources.ps1' -ErrorAction Stop; Write-Host 'Download successful.' -ForegroundColor Green; & '%~dp0Scan-GTAVEnhanced-Resources.ps1' } catch { Write-Host 'ERROR:' -ForegroundColor Red; Write-Host $_ -ForegroundColor Red; Read-Host 'Press Enter to close' }"
pause
