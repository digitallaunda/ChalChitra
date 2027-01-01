#!/bin/bash
# Triggers the hook-gate skill when a new video starts.
#  - UserPromptSubmit: the user asks for a new video/reel  -> remind Claude to run hook-gate first
#  - PostToolUse(Bash): tools/new.sh created a project       -> remind Claude to run hook-gate for that project
in=$(cat)
event=$(printf '%s' "$in" | jq -r '.hook_event_name // ""')
say() { jq -n --arg e "$1" --arg c "$2" '{hookSpecificOutput:{hookEventName:$e,additionalContext:$c}}'; exit 0; }
MSG='ChalChitra rules (full steps: docs/SOP.md; where things stand: tools/status.py): (0) The topic must be in the IP content plan (content-plan skill, tools/plan.py); new.sh refuses an unplanned topic. (1) Every video belongs to a project + IP with locked branding: use the ip-brand skill, tools/new.sh <project> <ip> <video>, vo.py ip, build.sh ... ip; never restyle an IP inside film.html. (2) Research first: research-intake skill (researcher agent, tools/fetch.py, tools/facts.py check) until source/facts.md passes, with facts AND viewer questions (viewer_q rows); only what is in that sheet may be used. (3) Run the hook-gate skill BEFORE writing any script, vo.txt or film.html. Hooks are written ONLY by the hook-designer agent (Fable 5.2, follows the hook-craft skill), then cut and rewritten by the independent hook-judge agent, then timed with hook_measure.py (the judge shortens what is too long). Show the user at least 5 hooks that passed the judge and the timing; the user picks; only then write CHOSEN in source/hooks.md. Writes are blocked until then. (4) Script: script-gate skill (tools/script.py init/check, user approves, script.py approve, script.py vo); vo.txt and film.html are blocked until the script is checked and approved. (5) Production: production skill (captions.py, assets.py for every outside file, scene/motion/sound rules). (6) After every build: qa-gate skill (qa.py, qa-reviewer agent, review.py form, the user); approvals are recorded only with the words the user actually said.'
if [ "$event" = "UserPromptSubmit" ]; then
  p=$(printf '%s' "$in" | jq -r '.prompt // ""' | tr '[:upper:]' '[:lower:]')
  if printf '%s' "$p" | grep -Eq '(video|reel|vid|short)[^.?!]{0,25}(bana|banao|banana|bna|bnao|make|create)|(naya|new|ek|agla|next)[[:space:]]+(video|reel)|make-reel'; then say UserPromptSubmit "$MSG"; fi
  if printf '%s' "$p" | grep -Eq '(naya|new|ek)[[:space:]]+(ip|project|series|channel)|branding|brand[[:space:]]+(set|bana|lock)|design style|ip[[:space:]]+(bana|create|set)'; then say UserPromptSubmit 'ChalChitra: use the ip-brand skill (.claude/skills/ip-brand) to create or change a project/IP. Branding is set once (brand.json, ip.json, style.css, ip.js, starter.html, STYLE.md), shown to the user, then locked; locked files are blocked by brand-guard.sh.'; fi
elif [ "$event" = "PostToolUse" ]; then
  cmd=$(printf '%s' "$in" | jq -r '.tool_input.command // ""')
  # only when new.sh is actually run (command position), not when the text merely mentions it
  if printf '%s' "$cmd" | grep -Eq '(^|&&|;|\|)[[:space:]]*[^[:space:]`"'"'"']*tools/new\.sh[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]'; then say PostToolUse "A new video project was just created. $MSG"; fi
  if printf '%s' "$cmd" | grep -Eq '(^|&&|;|\|)[[:space:]]*[^[:space:]`"'"'"']*tools/build\.sh[[:space:]]+[^[:space:]]'; then say PostToolUse 'A film was just built. ChalChitra rule: run the qa-gate skill now (tools/qa.py <video_dir>, then the qa-reviewer agent, then the user). Do not call the video ready, show it as finished, deliver or publish it before all three layers pass.'; fi
fi
exit 0
