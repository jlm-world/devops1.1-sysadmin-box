#!/bin/bash
set -Eeuo pipefail

LOG_DIR="/var/log/nginx"
BACKUP_DIR="/var/log/nginx/old_logs"

mkdir -p "$BACKUP_DIR"

echo "Starting Nginx log cleanup: $(date)"

# Archive compressed logs older than one day
find "$LOG_DIR" -maxdepth 1 -type f -name "*.gz" -mtime +0 \
    -exec mv -t "$BACKUP_DIR" -- {} +

# Compress and archive plain logs older than seven days
find "$LOG_DIR" -maxdepth 1 -type f -name "*.log" -mtime +7 \
    -print0 | while IFS= read -r -d '' file; do
        gzip -f -- "$file"
        mv -- "$file.gz" "$BACKUP_DIR/"
    done

# Delete local archived logs older than 30 days
find "$BACKUP_DIR" -maxdepth 1 -type f -name "*.gz" -mtime +30 -delete

echo "Log cleanup completed: $(date)"
