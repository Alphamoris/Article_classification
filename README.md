# 📰 NewsLens AI — Multi-Model Article Classification

A production-ready article classification system built with **Streamlit**, leveraging **Machine Learning**, **Deep Learning**, and **Transformer** models. Deployed on **AWS** with EC2 hosting, RDS for user authentication, and S3 for model storage.

---

## Architecture

```
┌─────────────────────────────────────────────────────┐
│                   Streamlit UI                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────┐  │
│  │  Login   │  │  Input   │  │    Results        │  │
│  │  Form    │  │  Area    │  │  Category + Conf  │  │
│  └────┬─────┘  └────┬─────┘  └────────▲─────────┘  │
│       │              │                 │            │
├───────┼──────────────┼─────────────────┼────────────┤
│       ▼              ▼                 │            │
│  ┌─────────┐  ┌──────────────┐  ┌─────┴──────┐    │
│  │  Auth   │  │ Preprocessor │  │  Predictor  │    │
│  │ Module  │  │   Pipeline   │  │   Router    │    │
│  └────┬────┘  └──────┬───────┘  └──────┬──────┘    │
│       │              │                 │            │
├───────┼──────────────┼─────────────────┼────────────┤
│       ▼              │                 ▼            │
│  ┌─────────┐         │  ┌──────────────────────┐   │
│  │AWS RDS  │         │  │    Model Loader      │   │
│  │PostgreSQL│        │  │  (S3 / Local Cache)  │   │
│  └─────────┘         │  └──────────────────────┘   │
│                      │                              │
│              ┌───────┼───────────┐                  │
│              │  ML   │  DL  │ TR │                  │
│              │ TF-IDF│ LSTM │BERT│                  │
│              │ LogReg│ GRU  │Dist│                  │
│              │ RF/XGB│      │BERT│                  │
│              └───────┴──────┴────┘                  │
└─────────────────────────────────────────────────────┘
```

---

## Models

| Model | Type | Input | Key Traits |
|---|---|---|---|
| Logistic Regression | ML | TF-IDF vectors | Fast, interpretable baseline |
| Random Forest | ML | TF-IDF vectors | Robust ensemble, handles noise |
| XGBoost | ML | TF-IDF vectors | Gradient boosting, high accuracy |
| LSTM | DL | Padded sequences | Captures sequential patterns |
| GRU | DL | Padded sequences | Lighter LSTM alternative |
| BERT | Transformer | Tokenized text | State-of-the-art contextual NLU |
| DistilBERT | Transformer | Tokenized text | 40% smaller, 97% BERT performance |

Categories: **World** 🌍 · **Sports** ⚽ · **Business** 💼 · **Sci/Tech** 🔬

---

## Project Structure

```
├── app.py                  # Streamlit entry point
├── config.py               # Centralized configuration
├── database.py             # SQLAlchemy ORM (User, LoginLog)
├── auth.py                 # Login/signup UI & logic
├── preprocessing.py        # Text cleaning pipeline
├── model_loader.py         # S3/local model loading with caching
├── predictor.py            # Unified prediction interface
├── ui_components.py        # Reusable Streamlit widgets
├── styles.py               # Premium dark theme CSS
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── .streamlit/config.toml  # Streamlit theme configuration
├── setup_ec2.sh            # EC2 provisioning script
├── deploy.sh               # Deployment update script
├── streamlit_app.service   # systemd service file
└── models/                 # Model artifacts directory
```

---

## Local Development Setup

### 1. Clone and Install

```bash
git clone <your-repo-url>
cd Annee
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac
pip install -r requirements.txt
```

### 2. Place Model Files

Copy all model artifacts from Google Drive into the `models/` directory:

```
models/
├── logistic_regression.pkl
├── random_forest.pkl
├── xgboost_model (4).pkl
├── lstm_model.keras
├── gru_model.keras
├── bert_model.keras
├── distilbert_model.keras
├── tfidf_vectorizer (1).pkl
├── dl_tokenizer.pkl
├── label_encoder.pkl
├── tokenizer (1).json
├── tokenizer_config (1).json
├── special_tokens_map.json
└── vocab (1).txt
```

### 3. Configure Environment

```bash
copy .env.example .env
```

For local development, the default `DB_ENGINE=sqlite` uses a local SQLite database. No RDS needed.

### 4. Run

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## AWS Deployment

### RDS Setup (PostgreSQL)

1. Create an RDS PostgreSQL instance in the AWS Console
2. Note the endpoint, port, database name, username, and password
3. Ensure the security group allows inbound traffic on port 5432 from your EC2 instance

### S3 Setup (Model Storage)

1. Create an S3 bucket (e.g., `newslens-ai-models`)
2. Upload all model files to the `models/` prefix in the bucket
3. Create an IAM user with S3 read access and note the access keys

### EC2 Deployment

1. Launch an EC2 instance (Ubuntu 22.04, t3.medium or larger)
2. SSH into the instance and clone your repository:
   ```bash
   git clone <your-repo-url> /home/ubuntu/newsLens-ai
   ```
3. Edit the `.env` file with your AWS credentials:
   ```bash
   cd /home/ubuntu/newsLens-ai
   cp .env.example .env
   nano .env
   ```
   Set `DB_ENGINE=postgresql` and fill in all RDS, S3, and AWS credentials.

4. Run the setup script:
   ```bash
   chmod +x setup_ec2.sh
   ./setup_ec2.sh
   ```

5. Open port 8501 in the EC2 Security Group (inbound rules)

6. Access the app at `http://<your-ec2-public-ip>:8501`

### Updating the Deployment

```bash
ssh ubuntu@<your-ec2-ip>
cd /home/ubuntu/newsLens-ai
chmod +x deploy.sh
./deploy.sh
```

---

## Database Schema

### Users Table

| Column | Type | Description |
|---|---|---|
| id | Integer (PK) | Auto-increment |
| username | String(100) | Unique, indexed |
| password_hash | String(255) | bcrypt hashed |
| created_at | DateTime | UTC timestamp |

### Login Logs Table

| Column | Type | Description |
|---|---|---|
| id | Integer (PK) | Auto-increment |
| user_id | Integer (FK) | References users.id |
| login_timestamp | DateTime | UTC timestamp |
| selected_model | String(100) | Model used for classification |

---

## Tech Stack

- **Frontend**: Streamlit with custom CSS (glassmorphism dark theme)
- **ML Models**: scikit-learn, XGBoost
- **DL Models**: TensorFlow/Keras (LSTM, GRU)
- **Transformers**: Hugging Face Transformers (BERT, DistilBERT)
- **Database**: SQLAlchemy ORM → PostgreSQL (RDS) or SQLite (local)
- **Cloud**: AWS EC2, RDS, S3
- **Auth**: bcrypt password hashing
