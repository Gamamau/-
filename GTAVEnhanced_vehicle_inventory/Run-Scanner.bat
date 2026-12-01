@echo off
setlocal
powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "Invoke-WebRequest -UseBasicParsing 'https://raw.githubusercontent.com/Gamamau/-/main/GTAVEnhanced_vehicle_inventory/Scan-GTAVEnhanced-Resources.ps1' -OutFile '%~dp0Scan-GTAVEnhanced-Resources.ps1'; if ($?) { & '%~dp0Scan-GTAVEnhanced-Resources.ps1' }"
