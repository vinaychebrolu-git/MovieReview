from flask import Flask, request, jsonify

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib
from sklearn.metrics import accuracy_score

from Config.DB import connect_db

from Models.Pos import Pos
from Models.Neg import Neg

app = Flask(__name__)
connect_db()

df = pd.read_csv("movie_review.csv")

vectorize = CountVectorizer()
x = vectorize.fit_transform(df["text"])
df["tag"] = df["tag"].str.strip().str.lower()
y = df["tag"].map({"pos": 1, "neg": 0})

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size = 0.2, random_state = 42)

model = LogisticRegression()
model.fit(x_train, y_train)

joblib.dump(model, "model.pkl")
joblib.dump(vectorize, "vectorizer.pkl")

y_predict = model.predict(x_test)

# print(accuracy_score(y_test, y_predict))


@app.route('/', methods=['GET'])
def home():
    return "Welcome to the Movie Review API!"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    model1 = joblib.load("model.pkl")
    vectorizer1 = joblib.load("vectorizer.pkl")

    # review = data["Review"].lower()
    i = vectorizer1.transform([data["Review"]])
    pred = model1.predict(i)[0]
    prob = model1.predict_proba(i)[0][pred]

    if pred == 1:
        Pos(review = data["Review"]).save()
        # return f"The review is POSITIVE with a probability of {prob:.2f}"
        return jsonify({"Prediction": "POSITIVE", "Probability": prob})
    else:
        Neg(review = data["Review"]).save()
        # return f"The review is NEGATIVE with a probability of {prob:.2f}"
        return jsonify({"Prediction": "NEGATIVE", "Probability": prob})
    
@app.route("/positive", methods=['GET'])
def positive_reviews():
    reviews = Pos.objects()
    # print(reviews[0].review)
    return jsonify([i.review for i in reviews])
    
@app.route("/negative", methods=['GET'])
def negative_reviews():
    reviews = Neg.objects()
    return jsonify([i.review for i in reviews])



app.run(debug = True, host = 'localhost', port = 5000)