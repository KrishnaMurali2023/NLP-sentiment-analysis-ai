import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.metrics import confusion_matrix
from datasets import load_dataset
import pandas as pd
import re
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV
from sklearn.metrics import classification_report, accuracy_score
from sklearn.model_selection import train_test_split

print("Loading IMDb dataset...")

# Load dataset
dataset = load_dataset("imdb")

# Convert to pandas dataframe
train_df = pd.DataFrame(dataset["train"])

# Use smaller sample for faster training
train_df = train_df.sample(5000, random_state=42)

print("Dataset loaded successfully.")
print(train_df.head())

# Text cleaning function
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z ]", "", text)
    return text

print("Cleaning text data...")

train_df["review"] = train_df["text"].apply(clean_text)

# Features and labels
X = train_df["review"]
y = train_df["label"]

print("Converting text into TF-IDF features...")

vectorizer = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1, 2),
    stop_words="english"
)

X_vectorized = vectorizer.fit_transform(X)

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Linear SVM model...")

# Model
base_model = LinearSVC()

model = CalibratedClassifierCV(base_model)

model.fit(X_train, y_train)

print("Model training completed.")

# Predictions
y_pred = model.predict(X_test)

# Evaluation
accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy:")
print(accuracy)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Save model
joblib.dump(model, "models/sentiment_model.pkl")

# Save vectorizer
joblib.dump(vectorizer, "models/vectorizer.pkl")

print("\nModel and vectorizer saved successfully.")

print("\n===== SAMPLE PREDICTIONS =====")

sample_reviews = [
    "This movie was absolutely amazing and inspiring",
    "Worst movie I have ever watched",
    "The acting was okay but story was boring"
]

for review in sample_reviews:

    cleaned = clean_text(review)

    vectorized = vectorizer.transform([cleaned])

    prediction = model.predict(vectorized)[0]

    probability = model.predict_proba(vectorized)[0]

    confidence = max(probability)

    sentiment = "Positive" if prediction == 1 else "Negative"

    print("\nReview:", review)
    print("Sentiment:", sentiment)
    print("Confidence:", round(confidence * 100, 2), "%")
    
print("\nGenerating confusion matrix...")

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6, 4))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Negative", "Positive"],
    yticklabels=["Negative", "Positive"]
)

plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Sentiment Analysis Confusion Matrix")

plt.show()
input("Press Enter to close...")

print("\nAnalyzing important words...")

feature_names = vectorizer.get_feature_names_out()

coefficients = model.calibrated_classifiers_[0].estimator.coef_[0]

top_positive_indices = coefficients.argsort()[-20:]
top_negative_indices = coefficients.argsort()[:20]

print("\nTop Positive Words:")

for index in reversed(top_positive_indices):
    print(feature_names[index], "->", round(coefficients[index], 3))

print("\nTop Negative Words:")

for index in top_negative_indices:
    print(feature_names[index], "->", round(coefficients[index], 3))