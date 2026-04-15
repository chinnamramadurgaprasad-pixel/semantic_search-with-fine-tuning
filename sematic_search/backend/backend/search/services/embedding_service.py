import os
import numpy as np
from sentence_transformers import SentenceTransformer


class EmbeddingService:
    def __init__(self):
        # ✅ Get correct base directory
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        # Move up to project root
        PROJECT_ROOT = os.path.dirname(BASE_DIR)

        # ✅ Correct absolute path
        model_path = os.path.join(PROJECT_ROOT, "search", "ml", "output_model")

        # print("Model path:", model_path)
        print("Model path exists:", os.path.exists(model_path))

        # ✅ Safe loading
        if os.path.exists(model_path):
            try:
                print("✅ Loading fine-tuned model")
                self.model = SentenceTransformer(model_path)
            except Exception as e:
                print("⚠️ Error loading fine-tuned model:", e)
                print("⚠️ Falling back to default model")
                self.model = SentenceTransformer("all-MiniLM-L6-v2")
        else:
            print("⚠️ Model not found, using default model")
            self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def encode(self, text):
        return self.model.encode(text).tolist()

    def cosine_similarity(self, a, b):
        a = np.array(a)
        b = np.array(b)
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))