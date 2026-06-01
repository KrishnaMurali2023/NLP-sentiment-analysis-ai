import joblib
from transformers import pipeline

print("Loading traditional ML model...")

# Load SVM model
model = joblib.load("models/sentiment_model.pkl")

# Load vectorizer
vectorizer = joblib.load("models/vectorizer.pkl")

print("Loading transformer model...")

# Load transformer
bert_classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

print("Hybrid AI system ready.\n")


def hybrid_predict(text):

    # ---------- SVM Prediction ----------
    transformed_text = vectorizer.transform([text])

    prediction = model.predict(transformed_text)[0]

    probabilities = model.predict_proba(transformed_text)[0]

    confidence = max(probabilities)
    
    # print(f"SVM Confidence: {confidence:.4f}")

    # ---------- High confidence ----------
    if confidence > 0.70:

        sentiment = "Positive" if prediction == 1 else "Negative"

        return {
            "model_used": "SVM",
            "sentiment": sentiment,
            "confidence": round(confidence * 100, 2)
        }

    # ---------- Medium or Low confidence ----------
    else:

        result = bert_classifier(text)[0]

        return {
            "model_used": "BERT",
            "sentiment": result["label"],
            "confidence": round(result["score"] * 100, 2)
        }


# Test reviews
reviews = [
    "This movie was incredible and emotional",
    "Worst film ever made",
    "The movie was okay, not too bad",
    "I expected more from the story"
]

print("===== HYBRID AI PREDICTIONS =====\n")

for review in reviews:

    result = hybrid_predict(review)

    print(f"Review: {review}")
    print(f"Model Used: {result['model_used']}")
    print(f"Sentiment: {result['sentiment']}")
    print(f"Confidence: {result['confidence']} %")
    print()
