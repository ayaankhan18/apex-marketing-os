<#
.SYNOPSIS
Apex Marketing OS — Cross-Agent 1-Command Installer for Windows PowerShell.

.DESCRIPTION
Copies or links (-Link) the 9 Tier A domain skills from skills\ into agent
skill directories, or installs the full Antigravity plugin bundle into
$HOME\.gemini\config\plugins\apex-marketing-os.
Strictly enforces the Two-Tier Skill Boundary (never copies Tier B .agents\skills\ into skills\).

.EXAMPLE
.\install.ps1 -Target antigravity-plugin
.\install.ps1 -Target claude -Link
.\install.ps1 -Target gemini-config -DryRun
#>
[CmdletBinding()]
param(
    [ValidateSet("antigravity-plugin", "agents", "claude", "gemini-config", "gemini", "cursor", "project", "")]
    [string]$Target = "",
    [string]$Path = "",
    [switch]$Link,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillsSrc = Join-Path $ScriptDir "skills"

$TierASkills = @(
    "apex-ads",
    "apex-blog",
    "apex-brand",
    "apex-email",
    "apex-prompts",
    "apex-research",
    "apex-simulation",
    "apex-social",
    "apex-strategy"
)

if (-not $Target -and -not $Path) {
    Write-Host "Select installation target:"
    Write-Host "  1) antigravity-plugin ($HOME\.gemini\config\plugins\apex-marketing-os) [Full OS + rules]"
    Write-Host "  2) gemini-config      ($HOME\.gemini\config\skills)"
    Write-Host "  3) gemini             ($HOME\.gemini\skills)"
    Write-Host "  4) claude             ($HOME\.claude\skills)"
    Write-Host "  5) agents             ($HOME\.agents\skills)"
    Write-Host "  6) cursor             ($HOME\.cursor\skills)"
    Write-Host "  7) project            (.\.agents\skills)"
    $choice = Read-Host "Choice [1-7]"
    switch ($choice) {
        "1" { $Target = "antigravity-plugin" }
        "2" { $Target = "gemini-config" }
        "3" { $Target = "gemini" }
        "4" { $Target = "claude" }
        "5" { $Target = "agents" }
        "6" { $Target = "cursor" }
        "7" { $Target = "project" }
        default { throw "Invalid selection: $choice" }
    }
}

function Install-DirectoryItem {
    param(
        [string]$Src,
        [string]$Dst
    )
    if ($DryRun) {
        if ($Link) {
            Write-Host "[DRY-RUN] link: $Dst -> $Src"
        } else {
            Write-Host "[DRY-RUN] copy: $Src -> $Dst"
        }
        return
    }

    $parent = Split-Path -Parent $Dst
    if (-not (Test-Path $parent)) {
        New-Item -ItemType Directory -Path $parent -Force | Out-Null
    }
    if (Test-Path $Dst) {
        Remove-Item -Path $Dst -Recurse -Force
    }

    if ($Link) {
        try {
            New-Item -ItemType SymbolicLink -Path $Dst -Target $Src -ErrorAction Stop | Out-Null
            Write-Host "[SYMLINKED] $Dst -> $Src"
        } catch {
            New-Item -ItemType Junction -Path $Dst -Target $Src | Out-Null
            Write-Host "[JUNCTION] $Dst -> $Src"
        }
    } else {
        Copy-Item -Path $Src -Destination $Dst -Recurse -Force
        Write-Host "[COPIED] $Dst"
    }
}

if ($Target -eq "antigravity-plugin") {
    $DestPlugin = Join-Path $HOME ".gemini\config\plugins\apex-marketing-os"
    if ($Link) {
        Install-DirectoryItem -Src $ScriptDir -Dst $DestPlugin
    } else {
        if ($DryRun) {
            Write-Host "[DRY-RUN] copy full plugin bundle -> $DestPlugin (preserving Two-Tier boundary)"
        } else {
            New-Item -ItemType Directory -Path $DestPlugin -Force | Out-Null
            $rootFiles = @("plugin.json", "SKILL.md", "AGENTS.md", "CLAUDE.md", "GEMINI.md", "ROUTING.md", "LICENSE", "NOTICE", "requirements.txt", "install.sh", "install.ps1")
            foreach ($f in $rootFiles) {
                $srcFile = Join-Path $ScriptDir $f
                if (Test-Path $srcFile) {
                    Copy-Item -Path $srcFile -Destination (Join-Path $DestPlugin $f) -Force
                }
            }
            $rootDirs = @("rules", "skills", ".agents", "brands", "commands", "docs", "evals", "governance", "schemas", "temp", "scratch")
            foreach ($d in $rootDirs) {
                $srcDir = Join-Path $ScriptDir $d
                $dstDir = Join-Path $DestPlugin $d
                if (Test-Path $srcDir) {
                    if (Test-Path $dstDir) { Remove-Item -Path $dstDir -Recurse -Force }
                    Copy-Item -Path $srcDir -Destination $dstDir -Recurse -Force
                }
            }
            Write-Host "[INSTALLED] Full Antigravity plugin -> $DestPlugin"
        }
    }
    Write-Host "Done. Start a new conversation and install Python deps: python -m pip install -r `"$DestPlugin\requirements.txt`""
    exit 0
}

$DestDir = ""
if ($Path) {
    $DestDir = $Path
} else {
    switch ($Target) {
        "agents"        { $DestDir = Join-Path $HOME ".agents\skills" }
        "claude"        { $DestDir = Join-Path $HOME ".claude\skills" }
        "gemini-config" { $DestDir = Join-Path $HOME ".gemini\config\skills" }
        "gemini"        { $DestDir = Join-Path $HOME ".gemini\skills" }
        "cursor"        { $DestDir = Join-Path $HOME ".cursor\skills" }
        "project" {
            $cwdResolved = (Resolve-Path ".").Path
            $repoResolved = (Resolve-Path $ScriptDir).Path
            if ($cwdResolved -eq $repoResolved) {
                throw "Refusing to copy Tier A skills into this source repo's .\.agents\skills\ (violates Two-Tier boundary)."
            }
            $DestDir = Join-Path "." ".agents\skills"
        }
    }
}

Write-Host "Installing 9 Tier A skills into: $DestDir"
foreach ($skill in $TierASkills) {
    $srcSkill = Join-Path $SkillsSrc $skill
    if (-not (Test-Path (Join-Path $srcSkill "SKILL.md"))) {
        Write-Warning "Skipping missing skill: $srcSkill"
        continue
    }
    Install-DirectoryItem -Src $srcSkill -Dst (Join-Path $DestDir $skill)
}

Write-Host "Done. Installed 9 Tier A domain skills cleanly (Tier B .agents\skills\ kept separate)."
