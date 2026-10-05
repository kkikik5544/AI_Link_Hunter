from flask import Flask, render_template, request
import joblib
import pandas as pd
from feature_extraction import extract_features

app = Flask(__name__)

model = joblib.load("model.pkl")


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        url = request.form["url"]

        features = extract_features(url)

        X = pd.DataFrame([features])

        prediction = model.predict(X)[0]

        if prediction == 1:
          result = "✅ الرابط آمن"
        else:
          result = "⚠️ الرابط مشبوه / تصيد"

    return render_template("index.html", result=result)


if __name__ == "__main__":
   app.run(debug=True, port=5001)