# Buxfer Sync Automation

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Automated bank account syncing for Buxfer using Selenium and Kubernetes CronJob. This script logs into your Buxfer account and triggers bank synchronization automatically.

## Features

- 🔄 **Automatic Syncing**: Triggers Buxfer bank account synchronization on schedule
- 🔐 **Secure**: Credentials managed via Kubernetes secrets
- 🐳 **Container-Ready**: Includes Dockerfile and Kubernetes manifests
- 🔒 **SOPS Encrypted Secrets**: Production secrets encrypted with age
- 🌐 **Headless Browser**: Runs in headless Chrome for server environments

## How It Works

1. Opens Buxfer login page in headless Chrome
2. Removes cookie consent banner if present
3. Logs in with provided email and password
4. Waits for redirect to dashboard
5. Locates and clicks the sync button
6. Waits for sync completion (or timeout)
7. Saves debugging screenshots on failure

## Deployment

### Using Kustomize (Recommended)

1. Create and encrypt your secret:
   ```bash
   cd k8s/overlays/prod
   # Copy the example and edit with your values
   cp ../../../secret.yaml.example secret.yaml

   # Edit secret.yaml with:
   # - BUXFER_EMAIL: Your Buxfer account email
   # - BUXFER_PASSWORD: Your Buxfer account password

   # Encrypt with SOPS
   sops -e secret.yaml > secret.enc.yaml
   rm secret.yaml  # Remove unencrypted version
   ```

2. Deploy using Kustomize:
   ```bash
   kubectl apply -k k8s/overlays/prod
   ```

3. Verify deployment:
   ```bash
   kubectl get cronjob -n automation
   kubectl get pods -n automation
   ```

### Manual Deployment

1. Build and push the image:
   ```bash
   docker build -t your-registry/buxfer-sync:latest .
   docker push your-registry/buxfer-sync:latest
   ```

2. Create your secret:
   ```bash
   kubectl create secret generic buxfer-credentials \
     --from-literal=BUXFER_EMAIL="your-email@example.com" \
     --from-literal=BUXFER_PASSWORD="your-password" \
     -n automation
   ```

3. Deploy the CronJob:
   ```bash
   kubectl apply -f k8s/base/cronjob.yaml
   ```

## Configuration

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `BUXFER_EMAIL` | Yes | Your Buxfer account email address |
| `BUXFER_PASSWORD` | Yes | Your Buxfer account password |

### Schedule

The default CronJob schedule is configured in `k8s/base/cronjob.yaml`:
- Default: Daily at 2 AM UTC
- Format: Standard cron syntax
- Adjust based on your bank's sync frequency requirements

## Troubleshooting

- **Login failures**: Verify credentials are correct in the secret
- **Sync button not found**: Check if Buxfer UI has changed (selector: `.syncAction`)
- **Debug screenshots**: Check `/tmp/buxfer_*.png` in the container on failure
- **Cookie banner**: Script automatically removes consent banner if present

## Technical Details

- **Browser**: Chromium in headless mode
- **Driver**: ChromeDriver at `/usr/bin/chromedriver`
- **Timeout**: 15 seconds for login, 10 seconds for sync button, 15 seconds for completion
- **Screenshots**: Saved to `/tmp/` on errors

## License

MIT License - see [LICENSE](LICENSE) file for details
