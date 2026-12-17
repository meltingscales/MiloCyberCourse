# Install everything MiloCyberCourse needs on Windows 10/11, using winget.
#
# Open PowerShell **as Administrator** (Start menu -> right-click PowerShell -> Run as administrator), then:
#     cd path\to\MiloCyberCourse
#     Set-ExecutionPolicy -Scope Process Bypass
#     .\scripts\bootstrap-windows.ps1
#
# Installs: Git, Python 3.12, Java 21, Logisim-evolution, LC3Tools, VS Code, and the grader's Python packages.
# Optional: -WithZed also installs the Zed editor. -WithWsl also installs WSL + Ubuntu (needed for course3 C).
param([switch]$WithZed, [switch]$WithWsl)

$ErrorActionPreference = "Stop"
$LogisimVersion = "5.1.0"
$Lc3ToolsVersion = "2.1.0"
$Milo = Join-Path $HOME ".milo"
$Repo = Split-Path -Parent $PSScriptRoot

function Say($text) { Write-Host "`n==> $text" -ForegroundColor Cyan }

$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
    Write-Warning "Not running as Administrator. Installers may pop up permission (UAC) prompts; say Yes to them."
}
if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
    throw "winget not found. Install 'App Installer' from the Microsoft Store, then run this again."
}

$packages = @(
    "Git.Git",
    "Python.Python.3.12",
    "EclipseAdoptium.Temurin.21.JRE",
    "logisim-evolution.logisim-evolution",
    "Microsoft.VisualStudioCode"
)
if ($WithZed) { $packages += "ZedIndustries.Zed" }

foreach ($id in $packages) {
    Say "winget install $id"
    winget install --id $id --exact --silent --accept-package-agreements --accept-source-agreements
    # exit code -1978335189 = already installed / no upgrade available; that's fine
    if ($LASTEXITCODE -ne 0 -and $LASTEXITCODE -ne -1978335189) {
        Write-Warning "$id may not have installed (exit code $LASTEXITCODE); continuing"
    }
}

# Pick up the PATH changes the installers just made
$env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")

New-Item -ItemType Directory -Force $Milo | Out-Null

# Remember which java.exe is Java 21, so an older Java elsewhere on PATH can't break Logisim
$java21 = Get-ChildItem "C:\Program Files\Eclipse Adoptium" -Filter java.exe -Recurse -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -match "\\(jre|jdk)-21" } | Select-Object -First 1
if ($java21) { Set-Content -Encoding utf8 (Join-Path $Milo "java-path.txt") $java21.FullName }
$ProgressPreference = "SilentlyContinue"   # makes Invoke-WebRequest much faster

Say "Logisim-evolution jar (used by the grader) -> $Milo\logisim-evolution.jar"
Invoke-WebRequest -UseBasicParsing -OutFile (Join-Path $Milo "logisim-evolution.jar") `
    "https://github.com/logisim-evolution/logisim-evolution/releases/download/v$LogisimVersion/logisim-evolution-$LogisimVersion-all.jar"

Say "LC3Tools $Lc3ToolsVersion installer"
$lc3Setup = Join-Path $Milo "LC3Tools-setup.exe"
Invoke-WebRequest -UseBasicParsing -OutFile $lc3Setup `
    "https://github.com/chiragsakhuja/lc3tools/releases/download/v$Lc3ToolsVersion/LC3Tools.$Lc3ToolsVersion.exe"
Start-Process -FilePath $lc3Setup -Wait

Say "Python packages for the grader"
py -3.12 -m pip install --user -q -r (Join-Path $Repo "requirements.txt")

if ($WithWsl) {
    Say "WSL + Ubuntu (for course3 C). Reboot when it asks, open 'Ubuntu', then run: bash scripts/bootstrap-linux.sh"
    wsl --install -d Ubuntu
}

Say "Done! Close and reopen your terminal so the new PATH takes effect."
Write-Host "  Grade your work:   py -m pytest"
Write-Host "  Logisim:           Start menu -> Logisim-evolution"
Write-Host "  LC3Tools:          Start menu -> LC3Tools"
Write-Host "  LC-3 from a shell: py grader\lc3.py run some.asm --trace"
Write-Host "  course3 (C) needs Linux: run this script again with -WithWsl"
