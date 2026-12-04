$ErrorActionPreference = 'Stop'
$p = Join-Path $PSScriptRoot 'dist\GBAForwarderStandalone-v1.7.4.exe'
$expected = ((Get-Content ([IO.Path]::ChangeExtension($p,'.sha256')) -Raw).Trim() -split '\s+')[0]
$actual = (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash
if ($actual -ne $expected) { throw 'SHA-256 mismatch' }
Write-Host "SHA-256 matches: $actual"
Get-AuthenticodeSignature -LiteralPath $p | Format-List Status,StatusMessage,SignerCertificate
Write-Host 'A matching checksum does not establish safety or publisher trust.'
