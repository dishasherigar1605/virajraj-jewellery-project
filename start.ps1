# PowerShell entry point that uses the unified Windows launcher.
$projectDir = Split-Path -Parent -Path $MyInvocation.MyCommand.Definition
Set-Location $projectDir
& (Join-Path $projectDir "start.bat")
