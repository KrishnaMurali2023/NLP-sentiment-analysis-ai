#Import Libraries
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

#create Dataset
data = [
    ("I love this phone", "positive"),
    ("This is amazing product", "positive"),
    ("Very good quality", "positive"),
    ("I am extremely happy", "positive"),
    ("Best purchase ever", "positive"),

    ("This is the worst product", "negative"),
    ("I hate it", "negative"),
    ("Very bad experience", "negative"),
    ("Not good at all", "negative"),
    ("Terrible quality", "negative"),

    ("It is okay", "neutral"),
    ("Nothing special", "neutral"),
    ("Average product", "neutral"),
]

#convert to table
df = pd.DataFrame(data, columns=["text", "sentiment"])
print(df)

#convert text to numbers
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["text"])

#labels
y = df["sentiment"]

#Test/Train Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# train model
model = LogisticRegression()
model.fit(X_train, y_train)


#Model Evaluation
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

#prediction Function
def predict_sentiment(text):
    text_vec = vectorizer.transform([text])
    prediction = model.predict(text_vec)
    return prediction[0]

#Testing AI
print(predict_sentiment("Lovely experince man"))
print(predict_sentiment("Very unpleasant experience"))

