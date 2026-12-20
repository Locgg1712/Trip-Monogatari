$ErrorActionPreference = 'Stop'
$jdk = Join-Path $HOME '.jdks/temurin-25'
$python = Join-Path $HOME 'AppData/Local/Python/bin/python.exe'
if (!(Test-Path $python)) { $python = (Get-Command python).Source }
$oldHome = $env:JAVA_HOME
$oldPath = $env:Path
Push-Location (Split-Path $PSScriptRoot)
try {
    if (Test-Path "$jdk/bin/java.exe") {
        $env:JAVA_HOME = $jdk
        $env:Path = "$jdk/bin;$oldPath"
    }
    $version = & java --version
    if ($LASTEXITCODE -ne 0 -or $version[0] -notmatch '\b25[. ]') { throw 'Java 25 required' }
    Write-Output $version[0]
    & $python -X utf8 tests/check_boss_studio.py
    if ($LASTEXITCODE -ne 0) { throw 'Boss studio checks failed' }
    & $python -X utf8 tests/validate.py
    if ($LASTEXITCODE -ne 0) { throw 'Repository validation failed' }
    & $python -X utf8 .agents/skills/minecraft-rpg-datapack-craft/scripts/dp_lint.py --dp datapack/trip_monogatari --rp resourcepack/trip_monogatari --target 26.3
    if ($LASTEXITCODE -ne 0) { throw 'Pack lint failed' }
} finally {
    $env:JAVA_HOME = $oldHome
    $env:Path = $oldPath
    Pop-Location
}
