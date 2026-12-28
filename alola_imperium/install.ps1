# Alola Imperium installer for Azahar (Windows PowerShell 5 or newer).
# Merges the Gen VII Expansion, its model file and Alola Imperium into Azahar's
# mods folder. It checks everything first, and renames an existing mod folder
# instead of deleting it.
param([string]$Version, [string]$Mods)
$ErrorActionPreference = 'Stop'
$here = $PSScriptRoot
$titles = @{ UltraSun = '00040000001B5000'; UltraMoon = '00040000001B5100' }
$names = 'UltraSun_v1.0', 'UltraSun_v1.2', 'UltraMoon_v1.0', 'UltraMoon_v1.2'

function Join([string]$root, [string[]]$parts) {
    foreach ($p in $parts) { $root = Join-Path $root $p }
    $root
}

$temp = $null
try {
    # 1. The Expansion: a zip or an extracted folder, beside this script
    $found = @($names | Where-Object {
        (Test-Path -LiteralPath (Join-Path $here "$_.zip")) -or (Test-Path -LiteralPath (Join-Path $here $_)) })
    if ($Version) { $found = @($found | Where-Object { $_ -eq $Version }) }
    if ($found.Count -eq 0) {
        throw "Put the Gen VII Expansion download for your game (for example UltraSun_v1.2.zip) in this folder: $here"
    }
    $pick = $found[0]
    if ($found.Count -gt 1) {
        for ($i = 0; $i -lt $found.Count; $i++) { Write-Host "  $($i + 1). $($found[$i])" }
        $n = 0
        if (-not [int]::TryParse((Read-Host 'Which game and version do you have? Type its number'), [ref]$n) -or
            $n -lt 1 -or $n -gt $found.Count) { throw 'That is not one of the numbers.' }
        $pick = $found[$n - 1]
    }
    $title = $titles[$pick.Split('_')[0]]
    Write-Host "Game: $pick"

    # 2. Azahar's mods folder
    if (-not $Mods) {
        $user = Join $env:APPDATA @('Azahar')
        if (-not (Test-Path -LiteralPath $user)) {
            $user = Read-Host 'Azahar was not found. In Azahar choose File > Open Azahar Folder, and paste that folder here'
            $user = $user.Trim('" ')
            if (-not $user -or -not (Test-Path -LiteralPath $user)) { throw 'That folder does not exist.' }
        }
        $Mods = Join $user @('load', 'mods')
    }
    $target = Join-Path $Mods $title

    # 3. The Expansion's files
    $exp = Join-Path $here $pick
    if (-not (Test-Path -LiteralPath $exp)) {
        Write-Host 'Unpacking the Expansion...'
        $temp = Join-Path ([IO.Path]::GetTempPath()) ('alola-' + [guid]::NewGuid())
        Expand-Archive -LiteralPath (Join-Path $here "$pick.zip") -DestinationPath $temp
        $exp = $temp
        if (Test-Path -LiteralPath (Join-Path $temp $pick)) { $exp = Join-Path $temp $pick }
    }
    foreach ($f in @('exefs', 'code.bin'), @('romfs', 'Battle.cro'), @('romfs', 'Bag.cro')) {
        if (-not (Test-Path -LiteralPath (Join $exp $f))) { throw "The Expansion download is incomplete: $($f -join '/') is missing." }
    }

    # 4. The model file: in the Expansion, beside this script, or already installed
    $model = @((Join $exp @('romfs', 'a', '0', '9', '4')), (Join-Path $here '4'),
               (Join $target @('romfs', 'a', '0', '9', '4'))) |
        Where-Object { Test-Path -LiteralPath $_ -PathType Leaf } | Select-Object -First 1
    if (-not $model) {
        throw "The Expansion's Pokemon model file is missing. Download it, extract it, and put the file named 4 in this folder: $here"
    }

    # 5. Does the code patch belong to this code.bin? Each changed spot must
    #    hold the original formula, or the finished one.
    $mod = Join $here @('install', $pick)
    $code = [IO.File]::ReadAllBytes((Join $exp @('exefs', 'code.bin')))
    $ips = [IO.File]::ReadAllBytes((Join $mod @('exefs', 'code.ips')))
    $okay = '812082E0232182E0', '822083E02C2182E0', '8120A0E11F2082E2', '8220A0E11F2082E2'
    for ($i = 5; $i -lt $ips.Length - 3; $i += 5 + $len) {
        $off = [int]$ips[$i] * 65536 + [int]$ips[$i + 1] * 256 + $ips[$i + 2]
        $len = [int]$ips[$i + 3] * 256 + $ips[$i + 4]
        $now = ''
        if ($off + $len -le $code.Length) { $now = [BitConverter]::ToString($code, $off, $len).Replace('-', '') }
        if ($okay -notcontains $now) {
            throw 'This Expansion build does not match Alola Imperium. Use release 2.0 of the Expansion. Nothing was installed.'
        }
    }

    # 6. Build the new folder beside the old one, then swap
    $new = "$target.new"
    if (Test-Path -LiteralPath $new) { Remove-Item -LiteralPath $new -Recurse -Force }
    New-Item -ItemType Directory -Force -Path $new | Out-Null
    Write-Host 'Copying files...'
    foreach ($src in $exp, $mod) {
        foreach ($d in 'exefs', 'romfs') { Copy-Item -LiteralPath (Join-Path $src $d) -Destination $new -Recurse -Force }
    }
    $nine = Join $new @('romfs', 'a', '0', '9')
    New-Item -ItemType Directory -Force -Path $nine | Out-Null
    Copy-Item -LiteralPath $model -Destination (Join-Path $nine '4') -Force

    # 7. Every Alola Imperium file must have arrived intact
    foreach ($f in Get-ChildItem -LiteralPath $mod -Recurse -File) {
        $copy = $new + $f.FullName.Substring($mod.Length)
        if ((Get-FileHash -LiteralPath $f.FullName).Hash -ne (Get-FileHash -LiteralPath $copy).Hash) { throw "Copy failed: $copy" }
    }
    if (Test-Path -LiteralPath $target) {
        $backup = Join-Path $Mods ("$title-backup-" + (Get-Date -Format 'yyyyMMdd-HHmmss'))
        Move-Item -LiteralPath $target -Destination $backup
        Write-Host "Your earlier mod folder was kept as: $backup"
    }
    Move-Item -LiteralPath $new -Destination $target
    Write-Host "Installed to: $target"
    Write-Host 'Start the game in Azahar and choose a new game. Open the Bag to get the starter kit.'
} catch {
    Write-Host "NOT INSTALLED: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
} finally {
    if ($temp -and (Test-Path -LiteralPath $temp)) { Remove-Item -LiteralPath $temp -Recurse -Force }
}
