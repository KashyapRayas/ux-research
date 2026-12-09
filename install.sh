#!/usr/bin/env bash
# Install the ux-design skill and its emil-design-eng companion for an AI agent.
#
# Usage:
#   ./install.sh                    personal install: ~/.claude/skills (OpenCode reads it too)
#   <repo>/install.sh --project     run from your project: installs to ./.claude/skills
#   <repo>/install.sh --opencode    run from your project: installs to ./.opencode/skills
#   ./install.sh --ux-only          install only ux-design, without the companion
#   ./install.sh --dry-run          show what would happen

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_UX="$SCRIPT_DIR/ux-design"
SRC_EMIL="$SCRIPT_DIR/emil-design-eng"
MODE="global"
DRY_RUN=0
UX_ONLY=0

for arg in "$@"; do
  case "$arg" in
    --project)  MODE="project" ;;
    --opencode) MODE="opencode" ;;
    --global)   MODE="global" ;;
    --ux-only)  UX_ONLY=1 ;;
    --dry-run)  DRY_RUN=1 ;;
    -h|--help)
      sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *)
      echo "Unknown option: $arg" >&2
      exit 1
      ;;
  esac
done

if [[ ! -f "$SRC_UX/SKILL.md" ]]; then
  echo "Error: $SRC_UX/SKILL.md not found." >&2
  exit 1
fi
if [[ "$UX_ONLY" -eq 0 && ! -f "$SRC_EMIL/SKILL.md" ]]; then
  echo "Error: $SRC_EMIL/SKILL.md not found. Use --ux-only to install just ux-design." >&2
  exit 1
fi

case "$MODE" in
  global)   DEST="$HOME/.claude/skills" ;;
  project)  DEST="$PWD/.claude/skills" ;;
  opencode) DEST="$PWD/.opencode/skills" ;;
esac

if [[ "$MODE" != "global" && "$PWD" == "$SCRIPT_DIR" ]]; then
  echo "Error: --$MODE installs into the current directory, which is this repository." >&2
  echo "cd into the project that should get the skill, then run: $SCRIPT_DIR/install.sh --$MODE" >&2
  exit 1
fi

echo "Source:      $SRC_UX"
if [[ "$UX_ONLY" -eq 0 ]]; then
  echo "             $SRC_EMIL"
fi
echo "Destination: $DEST/ux-design"
if [[ "$UX_ONLY" -eq 0 ]]; then
  echo "             $DEST/emil-design-eng"
fi

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "Dry run — no files changed."
  exit 0
fi

mkdir -p "$DEST"
rm -rf "$DEST/ux-design"
cp -R "$SRC_UX" "$DEST/ux-design"

if [[ "$UX_ONLY" -eq 0 ]]; then
  rm -rf "$DEST/emil-design-eng"
  cp -R "$SRC_EMIL" "$DEST/emil-design-eng"
fi

echo
echo "Installed:"
echo "  ux-design — SKILL.md, $(find "$DEST/ux-design/references" -name '*.md' ! -name 'README.md' | wc -l | tr -d ' ') references, $(find "$DEST/ux-design/assets" -name '*.md' | wc -l | tr -d ' ') templates"
if [[ "$UX_ONLY" -eq 0 ]]; then
  echo "  emil-design-eng — SKILL.md, craft companion (MIT, Emil Kowalski)"
fi
echo
echo "Try: \"Audit this signup form before we ship.\""
