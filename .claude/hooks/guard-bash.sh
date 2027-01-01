#!/bin/bash
# PreToolUse guard for Bash in ChalChitra (free-only prototype).
# Blocks: piping a download into a shell, and calls to paid generation APIs.
cmd=$(jq -r '.tool_input.command // ""')
deny() {
  jq -n --arg r "$1" '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:"deny",permissionDecisionReason:$r}}'
  exit 0
}
if printf '%s' "$cmd" | grep -Eiq '(curl|wget)[^|;&]*\|[[:space:]]*(sudo[[:space:]]+)?(ba|z)?sh\b|(irm|iwr|invoke-webrequest)[^|]*\|[[:space:]]*iex'; then
  deny "ChalChitra rule: never pipe a download into a shell. Download the script, read it, then ask the user."
fi
if printf '%s' "$cmd" | grep -Eiq '(higgsfield\.ai|elevenlabs\.io|api\.openai\.com|replicate\.com|runwayml\.com|suno\.(ai|com)|fal\.(ai|run)|stability\.ai)'; then
  deny "ChalChitra is free only: paid generation APIs are blocked. Use the free stack (video-kit, edge-tts, mix.mjs)."
fi
exit 0
