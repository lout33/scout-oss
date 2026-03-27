#!/usr/bin/env bash
set -euo pipefail

TOKENS="${SCOUT_MAX_TOKENS:-50000}"
DIR="$(cd "$(dirname "$0")" && pwd)"
LOG_DIR="$DIR/logs"
mkdir -p "$LOG_DIR"

while [[ $# -gt 0 ]]; do
    case "$1" in
        --tokens)
            TOKENS="$2"
            shift 2
            ;;
        *)
            echo "Unknown arg: $1"
            exit 1
            ;;
    esac
done

python3 -u "$DIR/agent.py" --tokens "$TOKENS" \
  --mission "Find the most interesting technical stories from the last 48 hours. For each story find the original source, the surprising angle, and why it matters." \
  > "$LOG_DIR/stories.log" 2>&1 &
PID_STORIES=$!

python3 -u "$DIR/agent.py" --tokens "$TOKENS" \
  --mission "Find builders publishing interesting experiments in public right now. Prioritize concrete repos, writeups, demos, and repeat signal over hype." \
  > "$LOG_DIR/builders.log" 2>&1 &
PID_BUILDERS=$!

python3 -u "$DIR/agent.py" --tokens "$TOKENS" \
  --mission "Find opportunities, grants, fellowships, programs, or calls for participation with clear deadlines and official source pages." \
  > "$LOG_DIR/opportunities.log" 2>&1 &
PID_OPPS=$!

wait "$PID_STORIES"
wait "$PID_BUILDERS"
wait "$PID_OPPS"

echo "Done. Logs in $LOG_DIR"
