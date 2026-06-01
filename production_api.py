from fastapi import FastAPI, BackgroundTasks
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import joblib
from transformers import pipeline

from db import cursor, conn
from datetime import datetime


app = FastAPI(
    title="Hybrid Sentiment AI",
    description="Production Sentiment Analysis API",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all (for dev)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#Loading trained Models
print("Loading SVM model...")

model = joblib.load("models/sentiment_model.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

print("SVM loaded.")

#Loading BERT
print("Loading BERT model...")

bert_classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

print("BERT loaded.")

#Defiing Request Schema
class TextRequest(BaseModel):
    text: str
    
def hybrid_predict(text):

    # Step 1: rule-based override
    negative_keywords = ["not", "don't", "hate", "no", "never", "bad", "worst"]

    if any(word in text.lower() for word in negative_keywords):
        result = bert_classifier(text)[0]
        return {
            "model_used": "BERT-Override",
            "sentiment": result["label"].upper(),
            "confidence": round(result["score"] * 100, 2)
        }

    # Step 2: SVM prediction
    transformed_text = vectorizer.transform([text])
    prediction = model.predict(transformed_text)[0]
    probabilities = model.predict_proba(transformed_text)
    confidence = max(probabilities[0])

    if confidence > 0.85:
        return {
            "model_used": "SVM",
            "sentiment": "POSITIVE" if prediction == 1 else "NEGATIVE",
            "confidence": round(confidence * 100, 2)
        }

    # Step 3: fallback to BERT
    result = bert_classifier(text)[0]

    return {
        "model_used": "BERT",
        "sentiment": result["label"].upper(),
        "confidence": round(result["score"] * 100, 2)
    }
        

def run_prediction(text):
    return hybrid_predict(text)
    
@app.get("/")
def home():
    return {
        "status": "running",
        "service": "Hybrid Sentiment AI"
    }

def log_to_db(text, model_used, sentiment, confidence):
    cursor.execute("""
    INSERT INTO predictions (text, model_used, sentiment, confidence, timestamp)
    VALUES (?, ?, ?, ?, ?)
    """, (
        text,
        model_used,
        sentiment,
        confidence,
        datetime.now().isoformat()
    ))

    conn.commit()

@app.post("/predict")
async def predict(request: TextRequest, background_tasks: BackgroundTasks):

    result = hybrid_predict(request.text)

    # background DB logging 
    background_tasks.add_task(
        log_to_db,
        request.text,
        result["model_used"],
        result["sentiment"],
        result["confidence"]
    )

    return result

@app.get("/analytics/predictions")
def get_predictions():
    cursor.execute("SELECT * FROM predictions ORDER BY id DESC")
    rows = cursor.fetchall()

    return JSONResponse(content={
        "data": rows
    })
    
@app.get("/analytics/model-usage")
def model_usage():
    cursor.execute("""
        SELECT model_used, COUNT(*) 
        FROM predictions 
        GROUP BY model_used
    """)
    rows = cursor.fetchall()

    return {"data": rows}

@app.get("/analytics/sentiment")
def sentiment_stats():
    cursor.execute("""
        SELECT UPPER(sentiment), COUNT(*) 
        FROM predictions 
        GROUP BY UPPER(sentiment)
    """)
    rows = cursor.fetchall()

    return {"data": rows}
