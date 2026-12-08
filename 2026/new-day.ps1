# Creates a folder for a new day from the templates.
# Usage (from the 2026 folder):  .\new-day.ps1 2
param([Parameter(Mandatory = $true)][int]$Day)

$name = "dec$Day"
$dir = Join-Path $PSScriptRoot $name
if (Test-Path $dir) { Write-Host "$name already exists, not touching it."; exit 1 }

New-Item -ItemType Directory $dir | Out-Null
(Get-Content (Join-Path $PSScriptRoot "template.java") -Raw) -replace "template", $name |
    Set-Content (Join-Path $dir "$name.java") -NoNewline
Copy-Item (Join-Path $PSScriptRoot "template.py") (Join-Path $dir "$name.py")
New-Item -ItemType File (Join-Path $dir "input.txt") | Out-Null
New-Item -ItemType File (Join-Path $dir "test.txt") | Out-Null

Write-Host "Created $name/ - paste your input into $name/input.txt and the example into $name/test.txt"
