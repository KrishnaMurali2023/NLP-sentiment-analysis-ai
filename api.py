#Imports
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

#Creating FastAPI app
app = FastAPI()

#Dataset
data = [
    ("I love this phone", "positive"),
    ("This is amazing product", "positive"),
    ("Very good quality", "positive"),
    ("I hate it", "negative"),
    ("This is the worst", "negative"),
    ("It is okay", "neutral"),
]

#Training model inside API
df = pd.DataFrame(data, columns=["text", "sentiment"])

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["text"])
y = df["sentiment"]

model = LogisticRegression()
model.fit(X, y)

#Defining Input Format
class TextRequest(BaseModel):
    text: str


#Creating API end-point
@app.post("/predict")
def predict_sentiment(request: TextRequest):
    text_vec = vectorizer.transform([request.text])
    prediction = model.predict(text_vec)
    
    return {
        "sentiment": prediction[0]
    }

