from flask import Flask, render_template, request, jsonify
import os
import json
from datetime import datetime

from utils.face_engine import extract_embedding, find_match
from utils.alert_system import send_alert
from utils.cities import cities

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
DB_FILE = "database.json"
MATCH_HISTORY = "match_history.json"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# -------------------------------
# Helper Functions
# -------------------------------

def load_database():

    if not os.path.exists(DB_FILE):
        return []

    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return []


def save_database(data):

    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)


def load_history():

    if not os.path.exists(MATCH_HISTORY):
        return []

    try:
        with open(MATCH_HISTORY, "r") as f:
            return json.load(f)
    except:
        return []


def log_match(name, confidence):

    history = load_history()

    log = {
        "name": name,
        "confidence": float(confidence),
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    history.append(log)

    with open(MATCH_HISTORY, "w") as f:
        json.dump(history, f, indent=4)


# -------------------------------
# Home Page
# -------------------------------

@app.route("/")
def home():

    data = load_database()

    return render_template(
        "index.html",
        children=data
    )


# -------------------------------
# Register Child
# -------------------------------

@app.route("/register", methods=["POST"])
def register():

    name = request.form.get("name")
    location = request.form.get("location")
    files = request.files.getlist("images")

    database = load_database()

    embeddings = []
    image_paths = []

    for file in files:

        if file.filename == "":
            continue

        filename = file.filename
        save_path = os.path.join(UPLOAD_FOLDER, filename)

        file.save(save_path)

        web_path = save_path.replace("\\", "/")

        embedding = extract_embedding(save_path)

        if embedding is not None:

            embeddings.append(embedding.tolist())
            image_paths.append(web_path)

    child = {
        "name": name,
        "location": location,
        "images": image_paths,
        "embeddings": embeddings
    }

    database.append(child)

    save_database(database)

    send_alert(name, location)

    return jsonify({
        "message": "Child Registered Successfully"
    })


# -------------------------------
# Match Face
# -------------------------------

@app.route("/match", methods=["POST"])
def match():

    print("Match API called")

    try:

        if "image" not in request.files:
            return jsonify({
                "match": "No file uploaded",
                "confidence": 0
            })

        file = request.files["image"]

        if file.filename == "":
            return jsonify({
                "match": "No image selected",
                "confidence": 0
            })

        path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(path)

        print("Image saved:", path)

        embedding = extract_embedding(path)

        if embedding is None:
            return jsonify({
                "match": "Face not detected",
                "confidence": 0
            })

        database = load_database()

        if len(database) == 0:
            return jsonify({
                "match": "Database empty",
                "confidence": 0
            })

        name, confidence = find_match(embedding, database)

        if name is None:
            name = "No Match Found"
            confidence = 0

        log_match(name, confidence)

        print("Match result:", name, confidence)

        return jsonify({
            "match": name,
            "confidence": float(confidence)
        })

    except Exception as e:

        print("MATCH ERROR:", e)

        return jsonify({
            "match": "Error detecting match",
            "confidence": 0
        })


# -------------------------------
# Alerts API
# -------------------------------

@app.route("/alerts")
def alerts():

    alerts_file = "alerts.json"

    if not os.path.exists(alerts_file):
        return jsonify([])

    with open(alerts_file, "r") as f:
        data = json.load(f)

    return jsonify(data)


# -------------------------------
# Match History API
# -------------------------------

@app.route("/history")
def history():

    history = load_history()

    return jsonify(history)


# -------------------------------
# City Search API
# -------------------------------

@app.route("/search-city")
def search_city():

    q = request.args.get("q", "").lower()

    result = [c for c in cities if q in c.lower()]

    return jsonify(result[:10])


# -------------------------------
# Run App
# -------------------------------

if __name__ == "__main__":

    print("Server running at:")
    print("http://127.0.0.1:5000")

    app.run(debug=True)