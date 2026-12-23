# Draft check: bash draft.sh PART "1 2 3" "4 5 6" ... writes PartN/work/draft-FIRST.jpg
cd "$(dirname "$0")/../Part$1"; shift
[ -f work/cues.json ] && [ -z "$DRAFT" ] || ../../.venv/Scripts/python.exe ../Series/timeline.py --draft
for g in "$@"; do node ../Series/render.mjs cues $g 2>&1 | grep -v ANGLE | cut -c1-300 | head -3; cp work/proof/page1.jpg "work/draft-${g%% *}.jpg"; done
