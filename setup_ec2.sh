#!/bin/bash
set -e

echo "========================================="
echo "  NewsLens AI - EC2 Setup Script"
echo "========================================="

sudo apt-get update -y
sudo apt-get upgrade -y

sudo apt-get install -y python3.10 python3.10-venv python3-pip git

APP_DIR="/home/ubuntu/newsLens-ai"

if [ ! -d "$APP_DIR" ]; then
    echo "Please clone your repository to $APP_DIR first."
    echo "Example: git clone <your-repo-url> $APP_DIR"
    exit 1
fi

cd "$APP_DIR"

python3.10 -m venv venv
source venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt

python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab'); nltk.download('stopwords')"

if [ ! -f .env ]; then
    cp .env.example .env
    echo ""
    echo "WARNING: .env file created from template."
    echo "Please edit /home/ubuntu/newsLens-ai/.env with your actual credentials."
    echo ""
fi

sudo cp streamlit_app.service /etc/systemd/system/streamlit_app.service
sudo systemctl daemon-reload
sudo systemctl enable streamlit_app.service
sudo systemctl start streamlit_app.service

echo ""
echo "========================================="
echo "  Setup Complete!"
echo "========================================="
echo ""
echo "  App URL: http://<your-ec2-public-ip>:8501"
echo ""
echo "  Ensure port 8501 is open in your EC2 Security Group."
echo ""
echo "  Commands:"
echo "    sudo systemctl status streamlit_app"
echo "    sudo systemctl restart streamlit_app"
echo "    sudo journalctl -u streamlit_app -f"
echo ""
