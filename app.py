from flask import Flask, render_template, request, send_from_directory
import pickle
import os

app = Flask(__name__)

# 👇 manually define static route
@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory(os.path.join(os.getcwd(), 'static'), filename)

model = pickle.load(open("model.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    if request.method == "POST":
        hours = float(request.form["hours"])
        attendance = float(request.form["attendance"])

        result = model.predict([[hours, attendance]])

        if result[0] == 1:
            prediction = "Pass ✅"
        else:
            prediction = "Fail ❌"

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True, port=5001)