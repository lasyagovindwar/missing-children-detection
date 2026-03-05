import pickle, os

ENCODINGS_FILE = "stored_encodings.pkl"
MATCH_HISTORY_FILE = "match_history.pkl"

def load_encodings():
    if os.path.exists(ENCODINGS_FILE):
        with open(ENCODINGS_FILE, "rb") as f:
            return pickle.load(f)
    return {}

def save_encodings(data):
    with open(ENCODINGS_FILE, "wb") as f:
        pickle.dump(data, f)

def load_match_history():
    if os.path.exists(MATCH_HISTORY_FILE):
        with open(MATCH_HISTORY_FILE, "rb") as f:
            return pickle.load(f)
    return []

def save_match_history(history):
    with open(MATCH_HISTORY_FILE, "wb") as f:
        pickle.dump(history, f)