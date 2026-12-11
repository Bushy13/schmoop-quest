#!/bin/bash
# After the chain: redo Dashy's nervous (broken file at Sprite Fusion) and Bean's shake (no rope)
cd "$(dirname "$0")"
while pgrep -f chain.sh >/dev/null; do sleep 10; done
bash run_jobs.sh dashy A
bash run_jobs.sh bean A
echo REDO DONE
