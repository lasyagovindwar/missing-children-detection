from deepface import DeepFace
import numpy as np
import json
import os

THRESHOLD_FILE = "threshold.json"


# -------------------------
# Load similarity threshold
# -------------------------

def load_threshold():

    if os.path.exists(THRESHOLD_FILE):
        with open(THRESHOLD_FILE, "r") as f:
            data = json.load(f)
            return data.get("threshold", 0.6)

    return 0.6


# -------------------------
# Extract Face Embedding
# -------------------------

def extract_embedding(image_path):

    try:

        result = DeepFace.represent(
            img_path=image_path,
            model_name="Facenet",
            enforce_detection=False
        )

        embedding = result[0]["embedding"]

        return embedding

    except Exception as e:

        print("Embedding error:", e)

        return None


# -------------------------
# Cosine Similarity
# -------------------------

def cosine_similarity(a, b):

    a = np.array(a)
    b = np.array(b)

    dot = np.dot(a, b)
    normA = np.linalg.norm(a)
    normB = np.linalg.norm(b)

    return dot / (normA * normB)


# -------------------------
# Find Match in Database
# -------------------------

def find_match(query_embedding, database):

    if query_embedding is None:
        return "No Face Found", 0

    threshold = load_threshold()

    best_name = "Unknown"
    best_score = -1

    for child in database:

        for emb in child["embeddings"]:

            score = cosine_similarity(query_embedding, emb)

            if score > best_score:
                best_score = score
                best_name = child["name"]

    if best_score < threshold:
        return "Unknown", float(best_score)

    return best_name, float(best_score)