# Hybrid Sentiment Analysis AI

## Project Overview

This project started as a basic sentiment analysis model and was progressively enhanced into a production-style AI application using machine learning, transformer models, REST APIs, databases, Docker, and a React analytics dashboard.

The system performs sentiment classification on user input and intelligently routes predictions through a hybrid architecture combining traditional machine learning and transformer-based deep learning.

## Technology Stack

### Backend
* Python
* FastAPI
* Scikit-Learn
* Transformers (BERT)
* SQLite
* Uvicorn
* Docker

### Frontend
* React
* Vite
* Axios
* Recharts
* jsPDF

# Development Journey

## Phase 1 — Traditional Machine Learning
### Goal
Build a basic sentiment analysis model using classical NLP techniques.

### Implemented
* Text preprocessing
* TF-IDF vectorization
* Support Vector Machine (SVM)
* Sentiment prediction API

### Result
The system could classify:
```text
Positive
Negative
```
sentiment with confidence scores.

## Phase 2 — Transformer Upgrade
### Goal
Improve prediction quality using modern NLP.

### Implemented
* Hugging Face Transformers
* BERT sentiment classifier
* Confidence-based prediction scoring

### Result
The model achieved significantly better contextual understanding compared to the traditional ML approach.

## Phase 3 — Hybrid AI Architecture
### Goa
Combine speed and accuracy.

### Implemented
Routing logic:
1. SVM predicts first
2. Confidence evaluated
3. Low-confidence predictions routed to BERT
4. Negative sentiment override handling

### Result
Benefits:
* Faster inference
* Lower computational cost
* Better prediction quality
* Production-style architecture

## Phase 4 — FastAPI Production AP
### Goal
Expose the model through REST APIs.

### Implemented
Endpoints:

```text
GET /
POST /predict
```

### Example Request
```json
{
  "text": "I love this project"
}
```

### Example Response
```json
{
  "sentiment": "Positive",
  "confidence": 98.5,
  "model_used": "BERT"
}
```

## Phase 5 — Database Logging
### Goal
Store predictions for analytics and monitoring.

### Implemented
SQLite database:
```text
sentiment_logs.db
```

Prediction storage:
* Text
* Model Used
* Sentiment
* Confidence
* Timestamp

### Result
Every prediction becomes part of a growing analytics dataset.

## Phase 6 — Analytics APIs
### Goal
Generate reporting data.

### Implemented
```text
GET /analytics/predictions
GET /analytics/model-usage
GET /analytics/sentiment
```
### Result
Backend provides real-time analytics data for dashboard visualization.

## Phase 7 — Async API Optimization
### Goal
Improve throughput and responsiveness.

### Implemented
* Async FastAPI endpoints
* Non-blocking prediction execution
* Background processing architecture

### Result
Better scalability and production readiness.


## Phase 8 — Docker Containerization
### Goal
Package the application for deployment.

### Implemented
* Dockerfile
* Containerized API
* Portable runtime environment

### Build
```bash
docker build -t sentiment-ai .
```
### Run
```bash
docker run -p 8000:8000 sentiment-ai
```
## Current Features
✔ Hybrid SVM + BERT Sentiment Analysis
✔ Confidence-based Model Routin
✔ Negative Sentiment Override
✔ SQLite Prediction Logging
✔ Analytics Endpoints
✔ Async FastAPI Backend
✔ Docker Support
✔ React Dashboard
✔ PDF Report Export

## Future Enhancements
* MongoDB integration
* Kubernetes deployment
* CI/CD pipelines
* User authentication
* Cloud deployment (AWS/Azure/GCP)
* Model monitoring
* Automated retraining pipeline

## ----------------------------------------------------------------------------------------------------------------------------------------
# Installation & Setup
## 1. Clone Repository
```bash
git clone https://github.com/YOUR_USERNAME/sentiment-analysis-ai.git
cd sentiment-analysis-ai
```
----------
## 2. Create Virtual Environment
### Windows
```bash
python -m venv venv
venv\Scripts\activate
```
----------
### Linux / Mac
```bash
python3 -m venv venv
source venv/bin/activate
```
-------
## 3. Install Backend Dependencies
```bash
pip install -r requirements.txt
```
---------
## 4. Start FastAPI Backend
```bash
uvicorn production_api:app --reload
```
Backend will start at:
```text
http://127.0.0.1:8000
```
API Documentation:
```text
http://127.0.0.1:8000/docs
```
---------
## 5. Open Frontend Folder
Open a new terminal:
```bash
cd frontend
```
Install dependencies:
```bash
npm install
```
------------------
## 6. Start React Dashboard
```bash
npm run dev
```
Frontend will start at:
```text
http://localhost:5173
```
(or another available port)
----------------
## 7. Generate Sample Predictions
Open FastAPI Swagger UI:
```text
http://127.0.0.1:8000/docs
```
Use:
```text
POST /predict
```
Example requests:
```json
{
  "text": "I love this project"
}
```
```json
{
  "text": "This service is terrible"
}
```
```json
{
  "text": "What a pleasant surprise!"
}
```
These predictions will automatically be stored in SQLite and displayed in the dashboard.
------------------
## Database
Prediction history is stored in:
```text
sentiment_logs.db
```
The database is created automatically on first run.
---------------------
## Docker Setup (Optional)
Build image:
```bash
docker build -t sentiment-ai .
```
Run container:
```bash
docker run -p 8000:8000 sentiment-ai
```
Backend becomes available at:
```text
http://localhost:8000
```
-------------------
## Project Structure
```text
sentiment-analysis-ai/
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── production_api.py
├── hybrid_sentiment.py
├── bert_sentiment.py
├── db.py
├── check_db.py
├── requirements.txt
├── Dockerfile
├── sentiment_logs.db
└── README.md
```