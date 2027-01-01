#!/bin/bash
# PreToolUse(Write|Edit): keep IP branding locked (skill: ip-brand).
#  1. Locked brand files (brand.json, ip.json, style.css, ip.js, starter.html, STYLE.md) cannot be edited while "locked": true.
#  2. A video's film.html inside an IP may only use the IP's colours and fonts and must keep the IP wiring (brand.py check).
in=$(cat)
f=$(printf '%s' "$in" | jq -r '.tool_input.file_path // ""')
deny() { jq -n --arg r "$1" '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:"deny",permissionDecisionReason:$r}}'; exit 0; }
case "$f" in */projects/*) ;; *) exit 0 ;; esac
d=$(dirname "$f"); b=$(basename "$f")
case "$b" in
  brand.json|ip.json|style.css|ip.js|starter.html|STYLE.md|data.json)
    for j in "$d/ip.json" "$d/brand.json"; do
      if [ -f "$j" ] && [ "$(jq -r '.locked // false' "$j")" = true ]; then
        deny "Brand lock: $b belongs to locked branding ($(basename "$d")). Do not change it. If the user explicitly asks for a branding change, they (or you, on their explicit instruction) set \"locked\": false in $(basename "$j") first, then lock it again."
      fi
    done ;;
  film.html)
    if [ -f "$d/../ip.json" ]; then
      tool=$(printf '%s' "$in" | jq -r '.tool_name // ""')
      if [ "$tool" = Write ]; then out=$(printf '%s' "$in" | jq -r '.tool_input.content // ""' | python3 "$CLAUDE_PROJECT_DIR/toolkit/video-kit/tools/brand.py" check-content "$f" full)
      else out=$(printf '%s' "$in" | jq -r '.tool_input.new_string // ""' | python3 "$CLAUDE_PROJECT_DIR/toolkit/video-kit/tools/brand.py" check-content "$f"); fi
      [ $? -ne 0 ] && deny "$out  Fix: follow $(basename "$(cd "$d/.." && pwd)")/STYLE.md."
    fi ;;
esac
exit 0
