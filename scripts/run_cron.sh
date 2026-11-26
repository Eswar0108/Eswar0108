#!/bin/bash
# Wrapper script for macOS cron job to ensure environment and paths are loaded
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"
LOG_FILE="$REPO_DIR/cron_activity.log"

echo "=========================================" >> "$LOG_FILE"
echo "Starting engagement sync at $(date)" >> "$LOG_FILE"
/opt/homebrew/bin/python3 "$SCRIPT_DIR/auto_engagement.py" >> "$LOG_FILE" 2>&1
EXIT_CODE=$?
echo "Finished engagement sync with exit code $EXIT_CODE at $(date)" >> "$LOG_FILE"
echo "=========================================" >> "$LOG_FILE"

exit $EXIT_CODE
