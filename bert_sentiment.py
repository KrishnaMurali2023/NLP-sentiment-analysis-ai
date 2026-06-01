from transformers import pipeline

print("Loading transformer sentiment model...")

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

print("Model loaded successfully.")

# Test reviews
reviews = [
    "This movie was absolutely fantastic!",
    "Worst experience ever.",
    "The acting was decent but story was slow.",
    "I really loved the cinematography and music."
]

print("\n===== TRANSFORMER PREDICTIONS =====\n")

for review in reviews:

    result = classifier(review)[0]

    label = result["label"]
    score = result["score"]

    print(f"Review: {review}")
    print(f"Sentiment: {label}")
    print(f"Confidence: {round(score * 100, 2)} %")
    print()