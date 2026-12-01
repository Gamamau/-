param(
    [string]$GamePath = "G:\Games\Epic Games\GTAVEnhanced",
    [string]$InventoryCsv = (Join-Path $PSScriptRoot "rpf_archives.csv")
)
$ErrorActionPreference = "Stop"
$Work = Join-Path $env:LOCALAPPDATA "GTAVEnhanced-RPF-Scanner"
$Log = Join-Path $Work "scanner.log"
$RawBase = "https://raw.githubusercontent.com/Gamamau/-/main/GTAVEnhanced_vehicle_inventory"
New-Item -ItemType Directory -Force -Path $Work | Out-Null
Start-Transcript -Path $Log -Append | Out-Null
try {
    Write-Host "=== Сканер ресурсов GTA V Enhanced ===" -ForegroundColor Cyan
    Write-Host "Игра: $GamePath"
    if (!(Test-Path (Join-Path $GamePath "GTA5_Enhanced.exe"))) { throw "Не найден GTA5_Enhanced.exe в $GamePath" }
    if (!(Test-Path $InventoryCsv)) {
        $InventoryCsv = Join-Path $Work "rpf_archives.csv"
        Write-Host "Загружаю список архивов из твоего отчёта GitHub..."
        Invoke-WebRequest -UseBasicParsing -Uri "$RawBase/rpf_archives.csv" -OutFile $InventoryCsv
    }

    # Select a real Python 3.10+ interpreter. Merge native stderr into output:
    # Windows PowerShell 5.1 otherwise treats native stderr as a terminating error
    # when ErrorActionPreference is Stop.
    $PythonExe = $null
    $PythonPrefix = @()
    $PyLauncher = Get-Command py.exe -ErrorAction SilentlyContinue
    if ($PyLauncher) {
        $Candidate = $PyLauncher.Source
        $Probe = & $Candidate -3.10 -c "import sys; print('%d.%d' % sys.version_info[:2])" 2>&1
        if ($LASTEXITCODE -eq 0) {
            $PythonExe = $Candidate
            $PythonPrefix = @("-3.10")
            Write-Host "Python: $($Probe -join ' ')"
        }
    }
    if (!$PythonExe) {
        $PythonCommand = Get-Command python.exe -ErrorAction SilentlyContinue
        if ($PythonCommand) {
            $Candidate = $PythonCommand.Source
            $Probe = & $Candidate -c "import sys; print('%d.%d' % sys.version_info[:2])" 2>&1
            if ($LASTEXITCODE -eq 0) {
                $VersionText = ($Probe -join "").Trim()
                if ($VersionText -match '^(\d+)\.(\d+)$' -and ([int]$Matches[1] -gt 3 -or ([int]$Matches[1] -eq 3 -and [int]$Matches[2] -ge 10))) {
                    $PythonExe = $Candidate
                    Write-Host "Python: $VersionText"
                }
            }
        }
    }
    if (!$PythonExe) { throw "Не найден рабочий Python 3.10+. Проверь установку Python и команду py -3.10." }

    $Zip = Join-Path $Work "source.zip"
    $Source = Join-Path $Work "gtav-enhanced-rpf-main"
    Write-Host "Загружаю совместимый RPF reader..."
    Invoke-WebRequest -UseBasicParsing -Uri "https://codeload.github.com/wjy000/gtav-enhanced-rpf/zip/refs/heads/main" -OutFile $Zip
    if (Test-Path $Source) { Remove-Item $Source -Recurse -Force }
    Expand-Archive -Path $Zip -DestinationPath $Work -Force
    $Requirements = Join-Path $Source "requirements.txt"
    $Scanner = Join-Path $PSScriptRoot "scan_gtav_enhanced_resources.py"
    if (!(Test-Path $Scanner)) {
        $Scanner = Join-Path $Work "scan_gtav_enhanced_resources.py"
        Write-Host "Загружаю скрипт индексирования..."
        Invoke-WebRequest -UseBasicParsing -Uri "$RawBase/scan_gtav_enhanced_resources.py" -OutFile $Scanner
    }

    Write-Host "Устанавливаю Python-зависимость..."
    $PipOutput = & $PythonExe @PythonPrefix -m pip install -r $Requirements 2>&1
    $PipExit = $LASTEXITCODE
    $PipOutput | ForEach-Object { Write-Host "$_" }
    if ($PipExit -ne 0) { throw "Не удалось установить зависимость Python (код $PipExit)." }

    $OutCsv = Join-Path $PSScriptRoot "vehicle_resource_index.csv"
    $ErrCsv = Join-Path $PSScriptRoot "rpf_scan_errors.csv"
    Write-Host "Сканирую RPF через memory mapping, без распаковки архивов целиком."
    $ScanOutput = & $PythonExe @PythonPrefix $Scanner --game $GamePath --archives-csv $InventoryCsv --output $OutCsv --errors $ErrCsv --reader $Source 2>&1
    $ScanExit = $LASTEXITCODE
    $ScanOutput | ForEach-Object { Write-Host "$_" }
    if ($ScanExit -gt 2) { throw "Сканер завершился с кодом $ScanExit" }

    Write-Host ""
    Write-Host "Результаты:" -ForegroundColor Green
    Write-Host $OutCsv; Write-Host $ErrCsv; Write-Host "Лог: $Log"
    if ($ScanExit -eq 2) { Write-Warning "Часть архивов не прочиталась. Смотри rpf_scan_errors.csv." }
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
