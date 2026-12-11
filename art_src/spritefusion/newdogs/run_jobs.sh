#!/bin/bash
# Runs one phase of a dog's jobs one at a time (parallel runs are refused). Skips jobs already
# completed, stops if credits fall below 30.   bash run_jobs.sh <dog> <phase>
cd "$(dirname "$0")/../.."
# The raincoat sets wait for the user to approve the coat look: delete newdogs/HOLD_COAT to let them run
if [ "$2" != coatA ] && [ "${2#coat}" != "$2" ] && [ -f spritefusion/newdogs/HOLD_COAT ]; then echo "HOLD: raincoat waits for approval"; exit 1; fi
ND=spritefusion/newdogs
for name in $(python3 $ND/make_jobs.py "$1" "$2"); do
  out=$ND/$1/${name#$1_}
  if grep -q '"completed"' "$out/events.jsonl" 2>/dev/null; then echo "skip $name"; continue; fi
  left=$(python3 sf_client.py credits)
  if [ "$left" -lt 30 ]; then echo "STOP: only $left credits"; exit 1; fi
  echo "== $name ($left credits)"
  python3 -u sf_client.py run $ND/jobs/$name.json "$out"
done
echo "PHASE DONE $1 $2, credits $(python3 sf_client.py credits)"
