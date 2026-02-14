#!/bin/bash
set -e

APP_DIR="/home/ubuntu/newsLens-ai"

echo "Deploying NewsLens AI..."

cd "$APP_DIR"
git pull origin main

source venv/bin/activate
pip install -r requirements.txt

sudo systemctl restart streamlit_app

echo "Deployment complete. Checking status..."
sudo systemctl status streamlit_app --no-pager
