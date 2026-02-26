#!/bin/bash
set -e
PROJECT_ID="${GCP_PROJECT_ID:-your-project}"
REGION="${GCP_REGION:-us-central1}"
gcloud services enable run.googleapis.com artifactregistry.googleapis.com aiplatform.googleapis.com --project=$PROJECT_ID
gcloud artifacts repositories create code-review-assistant --repository-format=docker --location=$REGION --project=$PROJECT_ID --quiet 2>/dev/null || true
IMAGE_TAG="$REGION-docker.pkg.dev/$PROJECT_ID/code-review-assistant/code-review-assistant:latest"
gcloud builds submit --tag=$IMAGE_TAG --project=$PROJECT_ID
gcloud run deploy code-review-assistant --image=$IMAGE_TAG --platform=managed --region=$REGION --allow-unauthenticated --project=$PROJECT_ID
echo "Done!"
