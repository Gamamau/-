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
    Write-Host "=== GTA V Enhanced resource scanner ===" -ForegroundColor Cyan
    Write-Host "Game: $GamePath"
    if (!(Test-Path (Join-Path $GamePath "GTA5_Enhanced.exe"))) { throw "GTA5_Enhanced.exe was not found in $GamePath" }
    if (!(Test-Path $InventoryCsv)) {
        $InventoryCsv = Join-Path $Work "rpf_archives.csv"
        Write-Host "Downloading archive list from GitHub inventory..."
        Invoke-WebRequest -UseBasicParsing -Uri "$RawBase/rpf_archives.csv" -OutFile $InventoryCsv
    }

    # Select an installed Python 3.10+ runtime through the Python launcher.
    # Resolve sys.executable so later pip/scanner calls use the actual interpreter,
    # not the launcher (which would require a version prefix on every invocation).
    $PythonExe = $null
    $PyLauncher = Get-Command py.exe -ErrorAction SilentlyContinue
    if ($PyLauncher) {
        $Candidate = $PyLauncher.Source
        $PreviousEap = $ErrorActionPreference
        $ErrorActionPreference = "Continue"
        try {
            $Probe = & $Candidate -3.12 -c "import sys; print(sys.executable)" 2>&1
            $ProbeExit = $LASTEXITCODE
        } finally {
            $ErrorActionPreference = $PreviousEap
        }
        if ($ProbeExit -eq 0 -and $Probe) {
            $PythonPath = ($Probe | Select-Object -Last 1).ToString().Trim()
            if (Test-Path $PythonPath) {
                $PythonExe = $PythonPath
                Write-Host "Python 3.12: $PythonExe"
            }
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
    if (!$PythonExe) {
        # Python is not installed: download the official per-user installer.
        # No administrator rights and no PATH changes are required.
        $PythonVersion = "3.12.10"
        $Installer = Join-Path $Work "python-$PythonVersion-amd64.exe"
        $PythonHome = Join-Path $Work "Python312"
        $PythonExe = Join-Path $PythonHome "python.exe"
        if (!(Test-Path $PythonExe)) {
            Write-Host "Python not found. Downloading official Python $PythonVersion installer..."
            Invoke-WebRequest -UseBasicParsing -Uri "https://www.python.org/ftp/python/$PythonVersion/python-$PythonVersion-amd64.exe" -OutFile $Installer
            Write-Host "Installing Python locally for this scanner..."
            $InstallArgs = @("/quiet", "InstallAllUsers=0", "TargetDir=$PythonHome", "Include_pip=1", "Include_launcher=0", "Include_test=0", "PrependPath=0", "Shortcuts=0")
            $InstallProcess = Start-Process -FilePath $Installer -ArgumentList $InstallArgs -Wait -PassThru
            if ($InstallProcess.ExitCode -ne 0 -or !(Test-Path $PythonExe)) {
                throw "Python installation failed. Installer exit code: $($InstallProcess.ExitCode)"
            }
        }
        Write-Host "Python is installed for this scanner."
    }

    # Verify the selected interpreter. Temporarily prevent PowerShell 5.1
    # from turning native stderr into a terminating PowerShell error.
    $PreviousEap = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try {
        $Probe = & $PythonExe -c "import sys; print('%d.%d' % sys.version_info[:2])" 2>&1
        $ProbeExit = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $PreviousEap
    }
    $VersionText = ($Probe -join "").Trim()
    if ($ProbeExit -ne 0 -or $VersionText -notmatch '^(\d+)\.(\d+)$' -or ([int]$Matches[1] -lt 3) -or ([int]$Matches[1] -eq 3 -and [int]$Matches[2] -lt 10)) {
        throw "Python did not start or version is below 3.10. Output: $VersionText"
    }
    Write-Host "Python: $VersionText"

    $Zip = Join-Path $Work "source.zip"
    $Source = Join-Path $Work "gtav-enhanced-rpf-main"
    Write-Host "Downloading compatible RPF reader..."
    Invoke-WebRequest -UseBasicParsing -Uri "https://codeload.github.com/wjy000/gtav-enhanced-rpf/zip/refs/heads/main" -OutFile $Zip
    if (Test-Path $Source) { Remove-Item $Source -Recurse -Force }
    Expand-Archive -Path $Zip -DestinationPath $Work -Force
    $Requirements = Join-Path $Source "requirements.txt"
    $Scanner = Join-Path $PSScriptRoot "scan_gtav_enhanced_resources.py"
    if (!(Test-Path $Scanner)) {
        $Scanner = Join-Path $Work "scan_gtav_enhanced_resources.py"
        Write-Host "Downloading resource indexer..."
        Invoke-WebRequest -UseBasicParsing -Uri "$RawBase/scan_gtav_enhanced_resources.py" -OutFile $Scanner
    }

    Write-Host "Installing Python dependency..."
    $PreviousEap = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try {
        $PipOutput = & $PythonExe -m pip install --disable-pip-version-check -r $Requirements 2>&1
        $PipExit = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $PreviousEap
    }
    $PipOutput | ForEach-Object { Write-Host "$_" }
    if ($PipExit -ne 0) { throw "Python dependency installation failed (exit code $PipExit)." }

    $OutCsv = Join-Path $PSScriptRoot "vehicle_resource_index.csv"
    $ErrCsv = Join-Path $PSScriptRoot "rpf_scan_errors.csv"
    Write-Host "Scanning RPF archives using memory mapping; archives are not fully unpacked."
    $PreviousEap = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try {
        $ScanOutput = & $PythonExe $Scanner --game $GamePath --archives-csv $InventoryCsv --output $OutCsv --errors $ErrCsv --reader $Source 2>&1
        $ScanExit = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $PreviousEap
    }
    $ScanOutput | ForEach-Object { Write-Host "$_" }
    if ($ScanExit -gt 2) { throw "Scanner exited with code $ScanExit" }

    Write-Host ""
    Write-Host "Results:" -ForegroundColor Green
    Write-Host $OutCsv; Write-Host $ErrCsv; Write-Host "Log: $Log"
    if ($ScanExit -eq 2) { Write-Warning "Some archives could not be read. See rpf_scan_errors.csv." }
} catch {
    Write-Host ""
    Write-Host "ERROR: $_" -ForegroundColor Red
    Write-Host "Details: $Log"
} finally {
    Stop-Transcript | Out-Null
    Write-Host ""
    Write-Host "Press Enter to close this window."
    [void](Read-Host)
}
