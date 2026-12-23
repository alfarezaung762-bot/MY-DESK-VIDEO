<#
.SYNOPSIS
  Pasang skill pihak ketiga ke .agents/skills dengan versi yang dikunci di skills/skills.lock.json.
.DESCRIPTION
  Tanpa parameter : ambil persis commit di lock file, lalu salin setiap folder ber-SKILL.md.
  -Latest         : tulis commit terbaru ke lock file dan tampilkan perubahannya, TANPA memasang.
                    Tinjau dulu (skill adalah instruksi yang dibaca agen), lalu jalankan lagi tanpa -Latest.
  Skill buatan sendiri (hyperframes-sfx) tidak disentuh.
#>
param([switch]$Latest)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$inbox = Join-Path $root "skills\lab\inbox"
$dest = Join-Path $root ".agents\skills"
$lockPath = Join-Path $root "skills\skills.lock.json"
$lock = Get-Content -Raw -Encoding UTF8 -Path $lockPath | ConvertFrom-Json
New-Item -ItemType Directory -Force -Path $inbox, $dest | Out-Null

function Invoke-Git {
  git @args
  if ($LASTEXITCODE -ne 0) { throw "git gagal: $args" }
}

foreach ($r in $lock.repos) {
  $dir = Join-Path $inbox $r.name
  Write-Host "=== $($r.name) ===" -ForegroundColor Cyan
  if (-not (Test-Path (Join-Path $dir ".git"))) {
    Invoke-Git clone -q --depth 1 --filter=blob:none --no-checkout $r.url $dir
    if ($r.sparse.Count -gt 0) { Invoke-Git -C $dir sparse-checkout set @($r.sparse) }
  }
  if ($Latest) {
    Invoke-Git -C $dir fetch -q --depth 1 origin HEAD
    $new = (git -C $dir rev-parse FETCH_HEAD).Trim()
    if ($new -eq $r.commit) { Write-Host "sudah terbaru"; continue }
    Invoke-Git -C $dir fetch -q --depth 1 origin $r.commit
    git -C $dir diff --stat $r.commit $new -- skills
    Write-Host "Lihat detailnya: git -C `"$dir`" diff $($r.commit) $new -- skills"
    $r.commit = $new
  } else {
    Invoke-Git -C $dir fetch -q --depth 1 origin $r.commit
    Invoke-Git -C $dir checkout -q --detach $r.commit
  }
}

if ($Latest) {
  $json = $lock | ConvertTo-Json -Depth 5
  [System.IO.File]::WriteAllText($lockPath, $json + "`n", (New-Object System.Text.UTF8Encoding $false))
  Write-Host "Lock file diperbarui. Tinjau, lalu jalankan tanpa -Latest untuk memasang." -ForegroundColor Yellow
  return
}

$synced = @()
foreach ($r in $lock.repos) {
  $dir = Join-Path $inbox $r.name
  $skillFiles = Get-ChildItem -Path $dir -Filter "SKILL.md" -Recurse -File |
    Where-Object { $_.FullName -notmatch "\\\.git\\" }
  foreach ($sf in $skillFiles) {
    $skillName = $sf.Directory.Name
    if ($skillName -eq "skills" -or $skillName -eq "hyperframes-sfx") { continue }
    if ($sf.Directory.Parent.FullName -eq $inbox) { continue }
    if ($r.only -and ($r.only -notcontains $skillName)) { continue }
    if ($synced -contains $skillName) { continue }
    $targetFolder = Join-Path $dest $skillName
    if (Test-Path $targetFolder) { Remove-Item -Recurse -Force $targetFolder }
    Copy-Item -Recurse -Force $sf.Directory.FullName $targetFolder
    $synced += $skillName
  }
}

Write-Host "Selesai: $($synced.Count) skill terpasang di $dest" -ForegroundColor Green
