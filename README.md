# Project 1 — SysAdmin Box

Automated Linux Server on AWS with Nginx, Log Cleanup, and S3 Backups.

## Overview

- Server: AWS EC2, Amazon Linux 2023
- Web server: Nginx
- Log maintenance: Bash and gzip
- Cloud backup: Python and boto3
- Storage: Amazon S3
- Automation: Root crontab
- Security: EC2 IAM role, no hardcoded AWS credentials
- Encryption: S3 server-side encryption (AES256)

## Screenshots

![Website running on Nginx](screenshots/website.png)

![S3 backup storage](screenshots/s3.png)

## How It Works

1. Nginx serves the website and generates access and error logs.
2. Logrotate rotates Nginx logs.
3. The Bash script archives rotated compressed logs older than one day.
4. It compresses plain log files older than seven days.
5. Local compressed archives older than 30 days are deleted.
6. The Python script uploads compressed logs to the S3 backups/ prefix.

## Automation Schedule

Root cron runs using UTC server time:

- 02:00 UTC — Log cleanup
- 02:10 UTC — S3 backup upload

India time: 07:30 and 07:40 IST.

Check schedules with: sudo crontab -l

Execution log: /var/log/sysadmin-backup.log

## Project Structure

```text
sysadmin-box/
├── README.md
├── screenshots/
│   ├── website.png
│   └── s3.png
└── scripts/
    ├── log-cleanup.sh
    └── s3-backup.py
```

## IAM and Security

- IAM role: sysadmin-box-ec2-s3-role
- EC2 obtains credentials through its attached IAM role.
- No AWS access keys are stored in the scripts.
- S3 uses AES256 server-side encryption.

## What I Learned

- Linux server administration and SSH
- Nginx configuration
- Linux permissions and ownership
- Bash scripting and log rotation
- Cron scheduling
- Python, boto3, and S3 uploads
- AWS IAM roles
- Git and GitHub version control

## Project Status

Completed: manual cleanup and S3 upload tests passed. Automatic cron execution is awaiting its next scheduled run.
