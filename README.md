# Buxfer Sync Automation

Automated bank account syncing for Buxfer using Selenium and Kubernetes CronJob.

## Overview

This automation logs into Buxfer, navigates to the dashboard, and clicks the sync button to trigger bank account synchronization.

## Authentication Flow

1. Enter email and password at https://www.buxfer.com/login
2. Click login button
3. Navigate to dashboard
4. Click sync button

## Deployment

### Using Kustomize (Recommended)

1. Create and encrypt your secret:
   ```bash
   cd k8s/overlays/prod
   # Edit secret.yaml with your credentials
   # Encrypt the secret with your preferred tool (e.g., SOPS, sealed-secrets)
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

2. Update `cronjob.yaml` with your image registry

3. Create secret from example:
   ```bash
   cp secret.yaml.example secret.yaml
   # Edit secret.yaml with your credentials
   ```

4. Apply resources:
   ```bash
   kubectl apply -f secret.yaml
   kubectl apply -f cronjob.yaml
   ```

## Configuration

- **Schedule**: Default is daily at 2 AM UTC (configured in `cronjob.yaml`)
- **Credentials**: Stored in Kubernetes secret `buxfer-credentials`

## Notes

- Runs in headless Chrome mode
- Screenshots saved to `/tmp/` on failure for debugging
- Cookie consent banner is automatically handled
