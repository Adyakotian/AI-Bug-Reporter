from flask import Flask, render_template, request, jsonify
import pickle

app = Flask(__name__)

# Load trained model
with open("bug_model.pkl", "rb") as file:
    model = pickle.load(file)

# Load vectorizer
with open("vectorizer.pkl", "rb") as file:
    vectorizer = pickle.load(file)

# Suggested departments
departments = {
    "UI": "Frontend Development Team",
    "Database": "Database Management Team",
    "Performance": "Performance Testing Team",
    "Network": "Network Engineering Team",
    "Security": "Security Testing Team",
    "Functional": "Software Testing Team"
}

# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()
    description = data.get("description", "").strip()

    if not description:
        return jsonify({"error": "Enter a bug description"})

    # Convert input text
    text = vectorizer.transform([description])

    # Predict category
    category = model.predict(text)[0]

    # Calculate model confidence
    confidence = max(model.predict_proba(text)[0]) * 100

    return jsonify({
        "category": category,
        "confidence": round(confidence, 2),
        "department": departments.get(category, "Development Team")
    })


if __name__ == "__main__":
    app.run(debug=True)