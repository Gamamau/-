param(
    [string]$GamePath = "G:\Games\Epic Games\GTAVEnhanced",
    [string]$InventoryCsv = (Join-Path $PSScriptRoot "rpf_archives.csv")
)
$ErrorActionPreference = "Stop"
$Work = Join-Path $env:LOCALAPPDATA "GTAVEnhanced-RPF-Scanner"
$Log = Join-Path $Work "scanner.log"
New-Item -ItemType Directory -Force -Path $Work | Out-Null
Start-Transcript -Path $Log -Append | Out-Null
try {
    Write-Host "=== Сканер ресурсов GTA V Enhanced ===" -ForegroundColor Cyan
    Write-Host "Игра: $GamePath"
    Write-Host "Список архивов: $InventoryCsv"
    if (!(Test-Path (Join-Path $GamePath "GTA5_Enhanced.exe"))) { throw "Не найден GTA5_Enhanced.exe в $GamePath" }
    if (!(Test-Path $InventoryCsv)) { throw "Не найден rpf_archives.csv. Положи CSV рядом со скриптом или укажи -InventoryCsv." }
    $Python = $null
    if (Get-Command py.exe -ErrorAction SilentlyContinue) { & py.exe -3.10 --version *> $null; if ($LASTEXITCODE -eq 0) { $Python = "py.exe" } }
    if (!$Python -and (Get-Command python.exe -ErrorAction SilentlyContinue)) { & python.exe --version *> $null; if ($LASTEXITCODE -eq 0) { $Python = "python.exe" } }
    if (!$Python) { throw "Не найден Python 3.10+. Установи Python с python.org и включи Add Python to PATH." }
    $Zip = Join-Path $Work "source.zip"
    $Source = Join-Path $Work "gtav-enhanced-rpf-main"
    Write-Host "Загружаю совместимый RPF reader..."
    Invoke-WebRequest -Uri "https://codeload.github.com/wjy000/gtav-enhanced-rpf/zip/refs/heads/main" -OutFile $Zip
    if (Test-Path $Source) { Remove-Item $Source -Recurse -Force }
    Expand-Archive -Path $Zip -DestinationPath $Work -Force
    $Requirements = Join-Path $Source "requirements.txt"
    $Scanner = Join-Path $PSScriptRoot "scan_gtav_enhanced_resources.py"
    if (!(Test-Path $Scanner)) { throw "Рядом со скриптом не найден scan_gtav_enhanced_resources.py" }
    Write-Host "Устанавливаю одну Python-зависимость..."
    if ($Python -eq "py.exe") { & py.exe -3.10 -m pip install -r $Requirements } else { & python.exe -m pip install -r $Requirements }
    if ($LASTEXITCODE -ne 0) { throw "Не удалось установить зависимость Python." }
    $OutCsv = Join-Path $PSScriptRoot "vehicle_resource_index.csv"
    $ErrCsv = Join-Path $PSScriptRoot "rpf_scan_errors.csv"
    Write-Host "Сканирую RPF через memory mapping, без распаковки архивов целиком."
    if ($Python -eq "py.exe") { & py.exe -3.10 $Scanner --game $GamePath --archives-csv $InventoryCsv --output $OutCsv --errors $ErrCsv --reader $Source }
    else { & python.exe $Scanner --game $GamePath --archives-csv $InventoryCsv --output $OutCsv --errors $ErrCsv --reader $Source }
    if ($LASTEXITCODE -gt 2) { throw "Сканер завершился с кодом $LASTEXITCODE" }
    Write-Host ""
    Write-Host "Результаты:" -ForegroundColor Green
    Write-Host $OutCsv; Write-Host $ErrCsv; Write-Host "Лог: $Log"
    if ($LASTEXITCODE -eq 2) { Write-Warning "Часть архивов не прочиталась. Смотри rpf_scan_errors.csv." }
} catch {
    Write-Host ""
    Write-Host "ОШИБКА: $_" -ForegroundColor Red
    Write-Host "Подробности: $Log"
} finally {
    Stop-Transcript | Out-Null
    Write-Host ""
    Write-Host "Нажми Enter, чтобы закрыть окно."
    [void](Read-Host)
}
