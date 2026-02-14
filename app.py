
from flask import Flask, render_template, request, jsonify
import os
import numpy as np
from PIL import Image
import random

app = Flask(__name__)
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Dummy prediction function (replace with real model later)
def predict_ecg(image_path):
    classes = ["Normal", "Arrhythmia", "Myocardial Infarction"]
    return random.choice(classes), round(random.uniform(85, 99), 2)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"})

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No file selected"})

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    result, confidence = predict_ecg(filepath)

    return jsonify({
        "prediction": result,
        "confidence": confidence
    })

if __name__ == "__main__":
    app.run(debug=True)
