#!/usr/bin/env bash
# Apex Marketing OS — Cross-Agent 1-Command Installer (install.sh)
# Copies or symlinks (--link) the 9 Tier A domain skills from skills/ into
# agent skill directories, or installs the full Antigravity plugin bundle.
# Strictly enforces the Two-Tier Skill Boundary (never copies Tier B .agents/skills/ into skills/).

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="$SCRIPT_DIR/skills"

TIER_A_SKILLS=(
  "apex-ads"
  "apex-blog"
  "apex-brand"
  "apex-email"
  "apex-prompts"
  "apex-research"
  "apex-simulation"
  "apex-social"
  "apex-strategy"
)

TARGET=""
CUSTOM_PATH=""
LINK_MODE=0
DRY_RUN=0

usage() {
  cat <<'EOF'
Apex Marketing OS — Cross-Agent Installer

Usage:
  ./install.sh --target <target> [--link] [--dry-run]
  ./install.sh --path <dir> [--link] [--dry-run]

Targets (9 Tier A Domain Skills from skills/):
  agents              -> ~/.agents/skills
  claude              -> ~/.claude/skills
  gemini-config       -> ~/.gemini/config/skills
  gemini              -> ~/.gemini/skills
  cursor              -> ~/.cursor/skills
  project             -> ./.agents/skills (external project workspace only)

Full Plugin Target (Antigravity Global Plugin Mode — includes rules/ & Tier B bridge):
  antigravity-plugin  -> ~/.gemini/config/plugins/apex-marketing-os

Options:
  --link              Create symlinks instead of copying files
  --dry-run           Preview actions without modifying disk
  -h, --help          Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target|-t)
      TARGET="${2:-}"
      shift 2
      ;;
    --path|-p)
      CUSTOM_PATH="${2:-}"
      shift 2
      ;;
    --link|-l)
      LINK_MODE=1
      shift
      ;;
    --dry-run|-n)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "[ERROR] Unknown argument: $1" >&2
      usage
      exit 1
      ;;
  esac
done

if [[ -z "$TARGET" && -z "$CUSTOM_PATH" ]]; then
  echo "Select installation target:"
  echo "  1) antigravity-plugin (~/.gemini/config/plugins/apex-marketing-os) [Full OS + rules]"
  echo "  2) gemini-config      (~/.gemini/config/skills)"
  echo "  3) gemini             (~/.gemini/skills)"
  echo "  4) claude             (~/.claude/skills)"
  echo "  5) agents             (~/.agents/skills)"
  echo "  6) cursor             (~/.cursor/skills)"
  echo "  7) project            (./.agents/skills)"
  read -r -p "Choice [1-7]: " choice
  case "$choice" in
    1) TARGET="antigravity-plugin" ;;
    2) TARGET="gemini-config" ;;
    3) TARGET="gemini" ;;
    4) TARGET="claude" ;;
    5) TARGET="agents" ;;
    6) TARGET="cursor" ;;
    7) TARGET="project" ;;
    *) echo "[ERROR] Invalid selection." >&2; exit 1 ;;
  esac
fi

install_item() {
  local src="$1"
  local dst="$2"

  if [[ $DRY_RUN -eq 1 ]]; then
    if [[ $LINK_MODE -eq 1 ]]; then
      echo "[DRY-RUN] symlink: $dst -> $src"
    else
      echo "[DRY-RUN] copy:    $src -> $dst"
    fi
    return 0
  fi

  mkdir -p "$(dirname "$dst")"
  rm -rf "$dst"
  if [[ $LINK_MODE -eq 1 ]]; then
    ln -s "$src" "$dst"
    echo "[LINKED] $dst -> $src"
  else
    cp -R "$src" "$dst"
    echo "[COPIED] $dst"
  fi
}

if [[ "$TARGET" == "antigravity-plugin" ]]; then
  DEST_PLUGIN="${HOME}/.gemini/config/plugins/apex-marketing-os"
  if [[ $LINK_MODE -eq 1 ]]; then
    install_item "$SCRIPT_DIR" "$DEST_PLUGIN"
  else
    if [[ $DRY_RUN -eq 1 ]]; then
      echo "[DRY-RUN] copy full plugin bundle -> $DEST_PLUGIN (preserving Two-Tier boundary)"
    else
      mkdir -p "$DEST_PLUGIN"
      for item in plugin.json SKILL.md AGENTS.md CLAUDE.md GEMINI.md ROUTING.md LICENSE NOTICE requirements.txt install.sh install.ps1; do
        [[ -f "$SCRIPT_DIR/$item" ]] && cp "$SCRIPT_DIR/$item" "$DEST_PLUGIN/$item"
      done
      for dir in rules skills .agents brands commands docs evals governance schemas temp scratch; do
        if [[ -d "$SCRIPT_DIR/$dir" ]]; then
          rm -rf "$DEST_PLUGIN/$dir"
          cp -R "$SCRIPT_DIR/$dir" "$DEST_PLUGIN/$dir"
        fi
      done
      echo "[INSTALLED] Full Antigravity plugin -> $DEST_PLUGIN"
    fi
  fi
  echo "Done. Restart/open a new conversation and install Python deps: pip install -r \"$DEST_PLUGIN/requirements.txt\""
  exit 0
fi

DEST_DIR=""
if [[ -n "$CUSTOM_PATH" ]]; then
  DEST_DIR="$CUSTOM_PATH"
else
  case "$TARGET" in
    agents)        DEST_DIR="${HOME}/.agents/skills" ;;
    claude)        DEST_DIR="${HOME}/.claude/skills" ;;
    gemini-config) DEST_DIR="${HOME}/.gemini/config/skills" ;;
    gemini)        DEST_DIR="${HOME}/.gemini/skills" ;;
    cursor)        DEST_DIR="${HOME}/.cursor/skills" ;;
    project)
      if [[ "$(pwd -P)" == "$(cd "$SCRIPT_DIR" && pwd -P)" ]]; then
        echo "[ERROR] Refusing to copy Tier A skills into this source repo's ./.agents/skills/ (violates Two-Tier boundary)." >&2
        exit 1
      fi
      DEST_DIR="./.agents/skills"
      ;;
    *)
      echo "[ERROR] Unknown target: $TARGET" >&2
      usage
      exit 1
      ;;
  esac
fi

echo "Installing 9 Tier A skills into: $DEST_DIR"
for skill in "${TIER_A_SKILLS[@]}"; do
  src_skill="$SKILLS_SRC/$skill"
  if [[ ! -f "$src_skill/SKILL.md" ]]; then
    echo "[WARN] Skipping missing skill: $src_skill" >&2
    continue
  fi
  install_item "$src_skill" "$DEST_DIR/$skill"
done

echo "Done. Installed 9 Tier A domain skills cleanly (Tier B .agents/skills/ kept separate)."
