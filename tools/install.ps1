# SPDX-License-Identifier: MIT
<#
.SYNOPSIS
    Install research-agent-skills into Codex CLI and/or Claude Code user skill directories.
.EXAMPLE
    .\tools\install.ps1 -Target codex
    .\tools\install.ps1 -Target claude
    .\tools\install.ps1 -Target all -DryRun
#>
[CmdletBinding()]
param(
    [ValidateSet("codex", "claude", "all")]
    [string]$Target = "all",

    [string[]]$Skill = @(),

    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent $PSScriptRoot
$SkillsRoot = Join-Path $RepoRoot "skills"

if (-not (Test-Path -Path $SkillsRoot -PathType Container)) {
    throw "Skills directory not found: $SkillsRoot"
}

$AvailableSkills = Get-ChildItem -Path $SkillsRoot -Directory | Sort-Object Name | ForEach-Object { $_.Name }
if ($Skill.Count -gt 0) {
    foreach ($s in $Skill) {
        if ($AvailableSkills -notcontains $s) {
            throw "Unknown skill '$s'. Available: $($AvailableSkills -join ', ')"
        }
    }
    $SelectedSkills = $Skill
} else {
    $SelectedSkills = $AvailableSkills
}

$TargetDirs = @()
if ($Target -eq "codex" -or $Target -eq "all") {
    $TargetDirs += "$HOME\.codex\skills"
}
if ($Target -eq "claude" -or $Target -eq "all") {
    $TargetDirs += "$HOME\.claude\skills"
}

foreach ($BaseDir in $TargetDirs) {
    if (-not $DryRun) {
        New-Item -ItemType Directory -Force -Path $BaseDir | Out-Null
    }
    foreach ($SkillName in $SelectedSkills) {
        $SrcDir = Join-Path $SkillsRoot $SkillName
        $DstDir = Join-Path $BaseDir $SkillName
        if ($DryRun) {
            Write-Host "[DRY-RUN] $SrcDir -> $DstDir"
            continue
        }
        if (Test-Path -Path $DstDir) {
            Remove-Item -Path $DstDir -Recurse -Force
        }
        Copy-Item -Path $SrcDir -Destination $DstDir -Recurse -Force
        Get-ChildItem -Path $DstDir -Recurse -Force | Where-Object {
            ($_.PSIsContainer -and $_.Name -eq "__pycache__") -or (-not $_.PSIsContainer -and $_.Extension -eq ".pyc")
        } | Remove-Item -Recurse -Force
        Write-Host "[INSTALLED] $SkillName -> $DstDir"
    }
}
