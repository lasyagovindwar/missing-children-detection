from deepface import DeepFace
import numpy as np

def get_face_embedding(image_path):
    try:
        embedding = DeepFace.represent(
            img_path=image_path,
            model_name="Facenet",
            enforce_detection=False
        )
        return np.array(embedding[0]["embedding"])
    except Exception as e:
        print("Error generating embedding:", e)
        return None