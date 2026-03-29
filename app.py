from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        gender = int(request.form["gender"])
        race = int(request.form["race"])
        parent_edu = int(request.form["parent_edu"])
        lunch = int(request.form["lunch"])
        test_prep = int(request.form["test_prep"])

        input_data = np.array([[gender, race, parent_edu, lunch, test_prep]])
        prediction = model.predict(input_data)[0]

        if prediction >= 120:
            result = "PASS ✅"
        else:
            result = "FAIL ❌"

        return render_template(
            "index.html",
            prediction=round(prediction, 2),
            result=result
        )

    except:
        return render_template("index.html", prediction="Error", result="Invalid Input")

if __name__ == "__main__":
    app.run( debug=True)

