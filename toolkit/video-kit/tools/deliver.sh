#!/bin/bash
# The only way a video leaves its project folder.   deliver.sh <video_dir>
# Refuses unless, for the exact out/film.mp4 on disk:  qa/result.json says pass  AND  qa/review.md starts with "REVIEW: PASS"
# AND the user approved it (qa/APPROVED, written only after the user says so).  Copies to ChalChitra/deliver/<project>/<ip>/.
set -e
V="$(cd "$1" && pwd)"; ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
F="$V/out/film.mp4"; [ -f "$F" ] || { echo "no out/film.mp4"; exit 1; }
sha=$(shasum -a 256 "$F" | cut -d' ' -f1)
fail() { echo "DELIVERY BLOCKED: $1"; exit 1; }
[ -f "$V/qa/result.json" ] || fail "no QA result. Run tools/qa.py $V"
[ "$(jq -r .pass "$V/qa/result.json")" = true ] || fail "automatic QA is FAIL (see qa/report.md)"
[ "$(jq -r .film_sha256 "$V/qa/result.json")" = "$sha" ] || fail "the film changed after QA. Run tools/qa.py again"
head -1 "$V/qa/review.md" 2>/dev/null | grep -q '^REVIEW: PASS' || fail "no independent review PASS (qa-reviewer agent writes qa/review.md)"
grep -q "${sha:0:12}" "$V/qa/review.md" || fail "the review is for a different film file. Review again"
grep -q "${sha:0:12}" "$V/qa/APPROVED" 2>/dev/null || fail "the user has not approved this film (qa/APPROVED with the film sha, written only on the user's OK)"
python3 "$(dirname "$0")/review.py" decisions "$V" >/dev/null || fail "not every QA warning has a written decision in NOTES.md (review.py decisions)"
rel="${V#$ROOT/projects/}"; out="$ROOT/deliver/$(dirname "$rel")"; mkdir -p "$out"
n=$(basename "$rel"); v=1; while [ -e "$out/${n}_v$v.mp4" ]; do v=$((v+1)); done
cp "$F" "$out/${n}_v$v.mp4"; cp "$V/qa/report.md" "$out/${n}_v$v.qa.md"
echo "delivered: $out/${n}_v$v.mp4"
