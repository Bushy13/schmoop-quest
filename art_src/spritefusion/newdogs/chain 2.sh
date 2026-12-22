#!/bin/bash
# Runs the remaining batches in order (the raincoat ones stop at HOLD_COAT until approved)
R="$(dirname "$0")/run_jobs.sh"
for step in "merlin A" "merlin B" "bean A" "bean B" "sparkles A" "sparkles B" "dashy A" "dashy B" "bean coatA" "sparkles coatA"; do
  bash "$R" $step || { echo "CHAIN STOPPED at $step"; exit 1; }
done
echo "CHAIN DONE"
