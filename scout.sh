#!/usr/bin/env bash
set -euo pipefail

TOKENS="${SCOUT_MAX_TOKENS:-50000}"
INTERVAL="${SCOUT_LOOP_INTERVAL_MINUTES:-30}"
MISSION=""
LOOP=false

while [[ $# -gt 0 ]]; do
    case "$1" in
        --tokens)
            TOKENS="$2"
            shift 2
            ;;
        --interval)
            INTERVAL="$2"
            shift 2
            ;;
        --mission)
            MISSION="$2"
            shift 2
            ;;
        --loop)
            LOOP=true
            shift
            ;;
        *)
            echo "Unknown arg: $1"
            exit 1
            ;;
    esac
done

DIR="$(cd "$(dirname "$0")" && pwd)"
ARGS=(--tokens "$TOKENS")

if [[ -n "$MISSION" ]]; then
    ARGS+=(--mission "$MISSION")
fi

if [[ "$LOOP" == true ]]; then
    ARGS+=(--interval "$INTERVAL" --loop)
fi

python3 "$DIR/agent.py" "${ARGS[@]}"
