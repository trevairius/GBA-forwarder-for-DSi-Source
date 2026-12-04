$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
py -3.13 Build-CI.py
if ($LASTEXITCODE -ne 0) { throw 'Build failed' }
