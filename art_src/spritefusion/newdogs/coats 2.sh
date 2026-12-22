#!/bin/bash
# After the redos: the raincoat sets for Bean (Whiskey shares them) and Sparkles
cd "$(dirname "$0")"
while pgrep -f redo.sh >/dev/null; do sleep 10; done
for step in "bean coatB" "bean coatC" "sparkles coatB" "sparkles coatC"; do
  bash run_jobs.sh $step || { echo "STOPPED at $step"; exit 1; }
done
echo "COATS DONE"
