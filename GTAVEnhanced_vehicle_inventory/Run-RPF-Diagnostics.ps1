param(
    [string]$GamePath = "G:\Games\Epic Games\GTAVEnhanced"
)
$ErrorActionPreference = "Stop"
$Work = Join-Path $env:LOCALAPPDATA "GTAVEnhanced-RPF-Scanner"
$RawBase = "https://raw.githubusercontent.com/Gamamau/-/main/GTAVEnhanced_vehicle_inventory"
New-Item -ItemType Directory -Force -Path $Work | Out-Null
try {
    Write-Host "=== GTA V Enhanced RPF diagnostics ===" -ForegroundColor Cyan
    if (!(Test-Path (Join-Path $GamePath "GTA5_Enhanced.exe"))) { throw "GTA5_Enhanced.exe not found: $GamePath" }

    $PythonExe = Join-Path $env:LOCALAPPDATA "Python\pythoncore-3.12-64\python.exe"
    if (!(Test-Path $PythonExe)) {
        $Py = Get-Command py.exe -ErrorAction SilentlyContinue
        if ($Py) {
            $Probe = & $Py.Source -3.12 -c "import sys; print(sys.executable)" 2>$null
            if ($LASTEXITCODE -eq 0 -and $Probe) { $PythonExe = ($Probe | Select-Object -Last 1).ToString().Trim() }
        }
    }
    if (!(Test-Path $PythonExe)) { throw "Python 3.12 was not found. The existing scanner setup should have installed it." }
    Write-Host "Python: $PythonExe"

    $Inventory = Join-Path $Work "rpf_archives.csv"
    $Diagnostic = Join-Path $Work "diagnose_rpf_archives.py"
    $Zip = Join-Path $Work "rpf-reader.zip"
    $Reader = Join-Path $Work "gtav-enhanced-rpf-main"
    $Output = Join-Path $env:USERPROFILE "Downloads\rpf_diagnostics.csv"
    $Errors = Join-Path $env:USERPROFILE "Downloads\rpf_scan_errors.csv"

    Write-Host "Downloading archive inventory and diagnostic script..."
    Invoke-WebRequest -UseBasicParsing -Uri "$RawBase/rpf_archives.csv" -OutFile $Inventory
    Invoke-WebRequest -UseBasicParsing -Uri "$RawBase/diagnose_rpf_archives.py?v=5fef36b520637a717592456dbb6a303830d801a5" -OutFile $Diagnostic

    Write-Host "Downloading RPF reader source..."
    Invoke-WebRequest -UseBasicParsing -Uri "https://codeload.github.com/wjy000/gtav-enhanced-rpf/zip/refs/heads/main" -OutFile $Zip
    if (Test-Path $Reader) { Remove-Item $Reader -Recurse -Force }
    Expand-Archive -Path $Zip -DestinationPath $Work -Force

    Write-Host "Checking Python dependency..."
    & $PythonExe -m pip install --disable-pip-version-check -r (Join-Path $Reader "requirements.txt")
    if ($LASTEXITCODE -ne 0) { throw "Could not install RPF reader dependency." }

    Write-Host "Inspecting seven failed archives and one known-good control..."
    & $PythonExe $Diagnostic --game $GamePath --archives-csv $Inventory --reader $Reader --output $Output --errors-csv $Errors
    if ($LASTEXITCODE -ne 0) { throw "Diagnostic script failed with exit code $LASTEXITCODE" }

    Write-Host ""
    Write-Host "Diagnostic complete:" -ForegroundColor Green
    Write-Host $Output
    Write-Host "No game archives were modified."
} catch {
    Write-Host ""
    Write-Host "ERROR: $_" -ForegroundColor Red
} finally {
    Write-Host ""
    Write-Host "Press Enter to close this window."
    [void](Read-Host)
}
