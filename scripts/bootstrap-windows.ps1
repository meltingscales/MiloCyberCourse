# Install everything MiloCyberCourse needs on Windows 10/11, using winget.
#
# Open PowerShell **as Administrator** (Start menu -> right-click PowerShell -> Run as administrator), then:
#     cd path\to\MiloCyberCourse
#     Set-ExecutionPolicy -Scope Process Bypass
#     .\scripts\bootstrap-windows.ps1
#
# Installs what the core courses need: Git, Python 3.12, VS Code, and the grader's Python packages.
# Anything already installed is skipped, so it's safe (and quick) to run again.
#
# Later tracks need more; add them when you get there (comma-separated, e.g. -Track architecture,c):
#     -Track architecture   Java 21, Logisim-evolution and LC3Tools (trackA-architecture)
#     -Track c              WSL + Ubuntu (trackB-C; then run scripts/bootstrap-linux.sh --track c inside Ubuntu)
#     -Track all            all of the above
# Optional: -WithZed also installs the Zed editor. -WithWsl is the old name for -Track c.
# -Reinstall installs/downloads everything again, even what's already there.
param(
    [ValidateSet("architecture", "c", "all")][string[]]$Track = @(),
    [switch]$WithZed, [switch]$WithWsl, [switch]$Reinstall
)
$Architecture = ($Track -contains "architecture") -or ($Track -contains "all")
$TrackC = ($Track -contains "c") -or ($Track -contains "all") -or $WithWsl

$ErrorActionPreference = "Stop"
$LogisimVersion = "5.1.0"
$Lc3ToolsVersion = "2.1.0"
$Milo = Join-Path $HOME ".milo"
$Repo = Split-Path -Parent $PSScriptRoot

function Say($text) { Write-Host "`n==> $text" -ForegroundColor Cyan }
function Skip($what) { Write-Host "    already installed: $what (skipping)" }
function Update-PathFromRegistry {
    $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")
}
function Test-Command($name) { [bool](Get-Command $name -ErrorAction SilentlyContinue) }
function Test-AnyPath([string[]]$paths) { [bool]($paths | Where-Object { $_ -and (Test-Path $_) }) }
# Is a program in "Apps & features"? (the uninstall list in the registry, for this user and for all users)
function Test-InstalledApp($pattern) {
    $keys = "HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*",
            "HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\*",
            "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*"
    [bool](Get-ItemProperty $keys -ErrorAction SilentlyContinue | Where-Object { $_.DisplayName -like $pattern })
}
# The default `py` is Python 3.12 or newer (`py -m pytest` uses the default, so that's the one that matters)
function Test-Python312 {
    if (-not (Test-Command py)) { return $false }
    $ErrorActionPreference = "Continue"   # (only in here) py's "no Python found" on stderr must not stop the script
    (py -c "import sys; print(sys.version_info >= (3, 12))" 2>$null) -eq "True"
}
# Path of a java.exe that is Java 21 or newer (Logisim 5 needs it), or $null
function Find-Java21 {
    $candidates = @(Get-ChildItem "C:\Program Files\*\*\bin\java.exe" -ErrorAction SilentlyContinue | ForEach-Object FullName)
    $candidates += @(Get-Command java -All -ErrorAction SilentlyContinue | ForEach-Object Source)
    foreach ($java in $candidates) {
        $line = cmd /c "`"$java`" -version 2>&1" | Select-Object -First 1   # via cmd: PowerShell 5 turns stderr into errors
        if ("$line" -match 'version "(\d+)(?:\.(\d+))?') {
            $major = [int]$Matches[1]
            if ($major -eq 1 -and $Matches[2]) { $major = [int]$Matches[2] }   # old style: "1.8.0" means Java 8
            if ($major -ge 21) { return $java }
        }
    }
    return $null
}

$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
    Write-Warning "Not running as Administrator. Installers may pop up permission (UAC) prompts; say Yes to them."
}
if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
    throw "winget not found. Install 'App Installer' from the Microsoft Store, then run this again."
}

Update-PathFromRegistry   # see programs installed since this window opened

# Each package with a test for "it's already here", whichever way it was installed (winget, a download, the Store...)
$packages = [ordered]@{
    "Git.Git"                             = { Test-Command git }
    "Python.Python.3.12"                  = { Test-Python312 }
    "Microsoft.VisualStudioCode"          = { (Test-Command code) -or (Test-AnyPath @(
                                                  "$env:LOCALAPPDATA\Programs\Microsoft VS Code\Code.exe",
                                                  "C:\Program Files\Microsoft VS Code\Code.exe")) }
}
if ($Architecture) {
    $packages["EclipseAdoptium.Temurin.21.JRE"]      = { [bool](Find-Java21) }
    $packages["logisim-evolution.logisim-evolution"] = { Test-InstalledApp "Logisim*" }
}
if ($WithZed) {
    $packages["ZedIndustries.Zed"] = { (Test-Command zed) -or (Test-AnyPath @("$env:LOCALAPPDATA\Programs\Zed\Zed.exe")) }
}

foreach ($id in $packages.Keys) {
    Say "winget install $id"
    if (-not $Reinstall -and (& $packages[$id])) { Skip $id; continue }
    winget install --id $id --exact --silent --accept-package-agreements --accept-source-agreements
    # exit code -1978335189 = already installed / no upgrade available; that's fine
    if ($LASTEXITCODE -ne 0 -and $LASTEXITCODE -ne -1978335189) {
        Write-Warning "$id may not have installed (exit code $LASTEXITCODE); continuing"
    }
}

Update-PathFromRegistry   # pick up the PATH changes the installers just made

New-Item -ItemType Directory -Force $Milo | Out-Null

$ProgressPreference = "SilentlyContinue"   # makes Invoke-WebRequest much faster

if ($Architecture) {
    # Remember which java.exe is Java 21+, so an older Java elsewhere on PATH can't break Logisim
    $java21 = Find-Java21
    if ($java21) { Set-Content -Encoding utf8 (Join-Path $Milo "java-path.txt") $java21 }
    else { Write-Warning "No Java 21 or newer found; Logisim won't run. Try: winget install EclipseAdoptium.Temurin.21.JRE" }

    Say "Logisim-evolution jar (used by the grader) -> $Milo\logisim-evolution.jar"
    $jar = Join-Path $Milo "logisim-evolution.jar"
    $jarStamp = Join-Path $Milo "logisim-evolution.version"
    if (-not $Reinstall -and (Test-Path $jar) -and (Test-Path $jarStamp) -and ((Get-Content $jarStamp -Raw).Trim() -eq $LogisimVersion)) {
        Skip "Logisim-evolution $LogisimVersion jar"
    } else {
        Invoke-WebRequest -UseBasicParsing -OutFile $jar `
            "https://github.com/logisim-evolution/logisim-evolution/releases/download/v$LogisimVersion/logisim-evolution-$LogisimVersion-all.jar"
        Set-Content -Encoding ascii $jarStamp $LogisimVersion
    }

    Say "LC3Tools $Lc3ToolsVersion installer"
    if (-not $Reinstall -and (Test-InstalledApp "LC3Tools*")) {
        Skip "LC3Tools"
    } else {
        $lc3Setup = Join-Path $Milo "LC3Tools-setup.exe"
        Invoke-WebRequest -UseBasicParsing -OutFile $lc3Setup `
            "https://github.com/chiragsakhuja/lc3tools/releases/download/v$Lc3ToolsVersion/LC3Tools.$Lc3ToolsVersion.exe"
        Start-Process -FilePath $lc3Setup -Wait
    }
}

Say "Python packages for the grader"
# Always run: installs only what requirements.txt has that Python lacks (a no-op when it's all there)
py -m pip install --user -q -r (Join-Path $Repo "requirements.txt")

if ($TrackC) {
    Say "WSL + Ubuntu (for trackB-C)"
    $distros = & {
        $ErrorActionPreference = "Continue"   # with no distro yet, wsl prints help on stderr
        if (-not (Test-Command wsl)) { return "" }
        $list = (wsl.exe -l -q 2>$null) -join " " -replace "`0", ""
        if ($LASTEXITCODE -eq 0) { $list } else { "" }   # the help text mentions Ubuntu, so the exit code matters
    }
    if (-not $Reinstall -and $distros -match "Ubuntu") {
        Skip "WSL with Ubuntu. Open 'Ubuntu' and run: bash scripts/bootstrap-linux.sh --track c"
    } else {
        Write-Host "Reboot when it asks, open 'Ubuntu', then run: bash scripts/bootstrap-linux.sh --track c"
        wsl --install -d Ubuntu
    }
}

Say "Done! Close and reopen your terminal so the new PATH takes effect."
Write-Host "  Check your setup:  py scripts\check_setup.py"
Write-Host "  Grade your work:   py -m pytest"
Write-Host "  Check a lesson:    py check.py 0a"
if ($Architecture) {
    Write-Host "  Logisim:           Start menu -> Logisim-evolution"
    Write-Host "  LC3Tools:          Start menu -> LC3Tools"
    Write-Host "  LC-3 from a shell: py grader\lc3.py run some.asm --trace"
} else {
    Write-Host "  Later, for trackA-architecture: run this script again with -Track architecture"
}
if (-not $TrackC) { Write-Host "  Later, for trackB-C (needs Linux): run this script again with -Track c" }
