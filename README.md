# AWS-Based Application Deployment with CI/CD

Automated deployment pipeline for a Python Flask web application hosted on AWS EC2 (Ubuntu Linux), served via Nginx and systemd, backed up to AWS S3 using least-privilege IAM roles, monitored with CloudWatch, and deployed automatically via GitHub Actions.

## Project Structure
- `app/` — Python Flask web application and `requirements.txt`
- `tests/` — Automated unit tests using `pytest`
- `deployment/` — Nginx reverse proxy and systemd service configurations
- `scripts/` — Bash automation scripts for deployment, backups, and server monitoring
- `.github/workflows/` — GitHub Actions CI/CD pipeline definition
