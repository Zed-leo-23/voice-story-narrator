#!/bin/bash
# Start (or watch) a Kaggle run and keep checking it until its audio is out.
#   tools/run_watch.sh "<story files, comma-separated, or empty for news>" "<release tags, space-separated>" [--no-dispatch SINCE_ISO]
# - Start check: Kaggle writes an "Update topic history" commit naming the story's
#   topic once the run really starts. While Kaggle says the run is queued or
#   running, keep waiting (pushing again only adds runs); otherwise dispatch again
#   after START_MIN minutes, up to MAX_REDISPATCH times.
# - Finish check: every tag's full_story.wav must be newer than before. A
#   "Run error" commit (automation_state/run_logs/last_error.txt) is printed as soon
#   as it appears. No audio FINISH_MIN minutes after the start -> stop and say so.
# Kaggle status needs the Kaggle API key in this environment's network secrets
# (host www.kaggle.com); without it the status check just reads empty.
R=repos/Zed-leo-23/voice-story-narrator
STORIES="$1"; TAGS="$2"; MODE="$3"; SINCE="$4"
START_MIN=${START_MIN:-15}; FINISH_MIN=${FINISH_MIN:-40}; MAX_REDISPATCH=${MAX_REDISPATCH:-1}
cd "$(dirname "$0")/.." || exit 1
kst() { TZ=Asia/Seoul date +%H:%M; }
stamp() { gh api $R/releases/tags/$1 --jq '.assets[] | select(.name=="full_story.wav") | .updated_at' 2>/dev/null || echo none; }
kstatus() { curl -s "https://www.kaggle.com/api/v1/kernels/status?userName=raon07&kernelSlug=daily-science-narration" | sed -n 's/.*"status":"\([^"]*\)".*/\1/p'; }
declare -A BEFORE
for t in $TAGS; do BEFORE[$t]=$(stamp $t); done
dispatch() {
  if [ -n "$STORIES" ]; then gh api -X POST $R/actions/workflows/daily-kaggle-trigger.yml/dispatches -f ref=main -f "inputs[story]=$STORIES" >/dev/null
  else gh api -X POST $R/actions/workflows/daily-kaggle-trigger.yml/dispatches -f ref=main >/dev/null; fi
  date -u +%Y-%m-%dT%H:%M:%SZ
}
TOPICS=""  # each story's 주제: a start only counts if its topic-history commit names one of them
for f in ${STORIES//,/ }; do t=$(sed -n 's/^주제:[[:space:]]*//p' "automation_state/scripts/$f" | head -1); TOPICS="$TOPICS|$t"; done
started_after() {  # epoch of the first topic-history commit after $1 for THIS run, or empty
  git fetch -q origin main 2>/dev/null
  for h in $(git log origin/main --since="$1" --reverse --format='%h' --grep="Update topic history"); do
    if [ -z "$STORIES" ] || git show "$h" | grep '^+' | grep '"topic"' | grep -qE "\"(${TOPICS#|})\""; then git show -s --format=%ct "$h"; return; fi
  done
}
if [ "$MODE" = "--no-dispatch" ]; then T0="$SINCE"; else T0=$(dispatch); fi
echo "$(kst) dispatched (since $T0)"
tries=0; START=""
while [ -z "$START" ]; do
  m=0; waited=0
  while [ $m -lt $START_MIN ] && [ $waited -lt 180 ]; do
    START=$(started_after "$T0"); [ -n "$START" ] && break
    st=$(kstatus); m=$((m + 1)); waited=$((waited + 1))
    [ $((waited % 10)) -eq 0 ] && echo "$(kst) kaggle: ${st:-?}"
    if [ "$st" = "queued" ] || [ "$st" = "running" ]; then m=0; fi
    sleep 60
  done
  if [ -z "$START" ]; then
    if [ $tries -ge $MAX_REDISPATCH ]; then echo "$(kst) NOT STARTED after $((tries+1)) tries (kaggle: $(kstatus))"; exit 2; fi
    tries=$((tries+1)); T0=$(dispatch); echo "$(kst) not started -> dispatched again (#$tries)"
  fi
done
echo "$(kst) started on Kaggle"
deadline=$(( START + FINISH_MIN*60 ))
SEEN_ERRS=""
while :; do
  done_n=0; n=0
  for t in $TAGS; do n=$((n+1)); cur=$(stamp $t); [ -n "$cur" ] && [ "$cur" != none ] && [ "$cur" != "${BEFORE[$t]}" ] && done_n=$((done_n+1)); done
  if [ $done_n -ge $n ]; then echo "$(kst) READY ($done_n/$n)"; exit 0; fi
  git fetch -q origin main 2>/dev/null
  errs=$(git log origin/main --since="$T0" --format='%h' --grep="^Run error")
  if [ -n "$errs" ] && [ "$errs" != "$SEEN_ERRS" ]; then
    SEEN_ERRS="$errs"
    echo "$(kst) RUN ERROR reported ($done_n/$n ready so far):"
    git show origin/main:automation_state/run_logs/last_error.txt 2>/dev/null | head -60
    nerr=$(echo "$errs" | wc -l)
    if [ $((nerr + done_n)) -ge $n ]; then exit 4; fi
  fi
  if [ $(date +%s) -gt $deadline ]; then echo "$(kst) NO AUDIO ${FINISH_MIN}m after start ($done_n/$n ready) -- likely crashed"; exit 3; fi
  sleep 60
done
