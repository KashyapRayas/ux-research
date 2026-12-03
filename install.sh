#!/usr/bin/env bash
# Install the ux-design skill for an AI agent.
#
# Usage:
#   ./install.sh              # personal Claude Code install (~/.claude/skills)
#   ./install.sh --project    # project install (.claude/skills)
#   ./install.sh --opencode   # OpenCode project install (.opencode/skills)
#   ./install.sh --dry-run    # show what would happen

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$SCRIPT_DIR/ux-design"
MODE="global"
DRY_RUN=0

for arg in "$@"; do
  case "$arg" in
    --project)  MODE="project" ;;
    --opencode) MODE="opencode" ;;
    --global)   MODE="global" ;;
    --dry-run)  DRY_RUN=1 ;;
    -h|--help)
      sed -n '2,10p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *)
      echo "Unknown option: $arg" >&2
      exit 1
      ;;
  esac
done

if [[ ! -f "$SRC/SKILL.md" ]]; then
  echo "Error: $SRC/SKILL.md not found. Run this from the repository root." >&2
  exit 1
fi

case "$MODE" in
  global)   DEST="$HOME/.claude/skills" ;;
  project)  DEST="$PWD/.claude/skills" ;;
  opencode) DEST="$PWD/.opencode/skills" ;;
esac

echo "Source:      $SRC"
echo "Destination: $DEST/ux-design"

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "Dry run — no files changed."
  exit 0
fi

mkdir -p "$DEST"
rm -rf "$DEST/ux-design"
cp -R "$SRC" "$DEST/ux-design"

echo
echo "Installed. The skill contains:"
echo "  SKILL.md, $(find "$DEST/ux-design/references" -name '*.md' ! -name 'README.md' | wc -l | tr -d ' ') references, $(find "$DEST/ux-design/assets" -name '*.md' | wc -l | tr -d ' ') templates"
echo
echo "Try: \"Audit this signup form before we ship.\""
