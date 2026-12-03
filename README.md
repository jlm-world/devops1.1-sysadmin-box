<div align="center">

# SysAdmin Box

**Automated Linux Server on AWS**

A hands-on project covering Linux administration, Nginx hosting, log management and automated S3 backups.

[Overview](#overview) · [Architecture](#architecture) · [Screenshots](#screenshots) · [Automation](#automation) · [Security](#security)

</div>

---

## Overview

This project involved setting up a Linux server on AWS, hosting a website with Nginx, and automating server maintenance.

I used Bash to manage old Nginx logs and Python with boto3 to upload backups to Amazon S3. Both scripts run automatically through cron.

| Component | Implementation |
|---|---|
| Cloud | AWS |
| Server | EC2 |
| Operating System | Amazon Linux 2023 |
| Web Server | Nginx |
| Log Management | Bash, gzip, Logrotate |
| Backup | Python, boto3 |
| Storage | Amazon S3 |
| Scheduling | Cron |
| Security | IAM Role |

## Architecture

The EC2 instance hosts the website and handles log maintenance. Scheduled scripts clean up old logs and upload compressed files to S3.

```mermaid
flowchart TD
    A[Website Visitor] --> B[EC2 Instance]
    B --> C[Nginx]
    C --> D[Website]
    C --> E[Nginx Logs]
    E --> F[Logrotate]
    F --> G[Bash Cleanup Script]
    G --> H[Compressed Archives]
    H --> I[Python / boto3]
    I --> J[Amazon S3]

    K[Cron Scheduler] --> G
    K --> I
    L[EC2 IAM Role] --> I
```

## How It Works

1. Nginx hosts the website and generates access and error logs.
2. Logrotate rotates the Nginx logs.
3. A Bash script archives rotated compressed logs older than one day.
4. Plain log files older than seven days are compressed using gzip.
5. Local compressed archives older than 30 days are deleted.
6. A Python script uploads compressed logs to the `backups/` prefix in S3.
7. Cron runs both scripts automatically every day.

## Screenshots

**Website hosted on EC2**

![Nginx Website](screenshots/website.png)

**Backups stored in Amazon S3**

![S3 Backup Storage](screenshots/s3.png)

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

## Automation

Both scripts are scheduled through the root crontab.

| UTC | IST | Task |
|---|---|---|
| 02:00 | 07:30 | Log cleanup |
| 02:10 | 07:40 | S3 backup |

**Cron configuration**

```cron
0 2 * * * /bin/bash /home/ec2-user/sysadmin-box/scripts/log-cleanup.sh >> /var/log/sysadmin-backup.log 2>&1

10 2 * * * /usr/bin/python3 /home/ec2-user/sysadmin-box/scripts/s3-backup.py >> /var/log/sysadmin-backup.log 2>&1
```

**Execution log:** `/var/log/sysadmin-backup.log`

## Security

- EC2 uses the attached IAM role `sysadmin-box-ec2-s3-role` to access S3.
- No AWS access keys are stored in the scripts.
- S3 uploads use AES256 server-side encryption.

## Testing

| Test | Result |
|---|---|
| Nginx website | Successful |
| Log cleanup script | Successful |
| S3 backup upload | Successful |
| IAM authentication | Verified |
| Automatic cron execution | Verified |

Both scheduled jobs executed successfully. Their execution and the resulting S3 uploads were checked through the server log.

## What I Learned

- Setting up and managing a Linux server on AWS
- Installing and configuring Nginx
- Working with Linux logs and file permissions
- Writing Bash scripts for maintenance tasks
- Scheduling jobs with cron
- Using Python and boto3 with AWS
- Managing S3 access through IAM roles
- Testing and troubleshooting server automation

---

**Status:** Completed

