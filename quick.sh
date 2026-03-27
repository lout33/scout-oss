#!/usr/bin/env bash
set -euo pipefail

TOKENS="${SCOUT_MAX_TOKENS:-15000}"
ARGS=()

while [[ $# -gt 0 ]]; do
    case "$1" in
        --tokens)
            TOKENS="$2"
            shift 2
            ;;
        *)
            ARGS+=("$1")
            shift
            ;;
    esac
done

DIR="$(cd "$(dirname "$0")" && pwd)"
python3 "$DIR/agent.py" --tokens "$TOKENS" "${ARGS[@]}"
