#!/bin/bash
# PreToolUse(Write|Edit): block writing a video's script / VO / film until its hook gate is complete.
# Gate complete = source/hooks.md designed by the hook-designer agent (Fable 5.2), with >= 5 top picks, and a CHOSEN line.
# Applies to projects/<category>/<name>/{source/script.md, source/vo.txt, film.html}.
f=$(jq -r '.tool_input.file_path // ""')
case "$f" in
  */projects/*/*/source/script.md|*/projects/*/*/source/vo.txt|*/projects/*/*/film.html) ;;
  *) exit 0 ;;
esac
proj=$(dirname "$f"); [ "$(basename "$proj")" = source ] && proj=$(dirname "$proj")
H="$proj/source/hooks.md"; why=""
# research first (IP videos): the facts sheet must have passed facts.py check and not changed since
if [ -f "$proj/../ip.json" ] && { [ ! -f "$proj/source/facts.ok" ] || [ "$(cut -d" " -f1 "$proj/source/facts.ok")" != "$(shasum -a 256 "$proj/source/facts.md" 2>/dev/null | cut -d" " -f1)" ]; }; then why="research is not done: source/facts.md has not passed tools/facts.py check (or changed since). Follow the research-intake skill."
elif [ -n "$why" ]; then :
elif ! grep -q '^DESIGNED-BY: hook-designer' "$H" 2>/dev/null; then why="hooks were not designed by the hook-designer agent (Fable 5.2). Spawn it with the Agent tool (subagent_type hook-designer)."
elif ! grep -q '^CHOSEN:' "$H"; then why="the user has not picked a hook yet. Show the >= 5 top picks and add 'CHOSEN: ...' to source/hooks.md."
elif [ -f "$proj/../ip.json" ] && [ "$(basename "$f")" != script.md ] && ! python3 "$CLAUDE_PROJECT_DIR/toolkit/video-kit/tools/script.py" status "$proj" 2>/dev/null; then why="the script gate is not done: source/script.md must pass tools/script.py check and be approved by the user (script.py approve). Then create vo.txt with script.py vo. Follow the script-gate skill."
fi
if [ -n "$why" ]; then
  jq -n --arg r "Hook gate ($(basename "$proj")): $why" '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:"deny",permissionDecisionReason:$r}}'
fi
exit 0
