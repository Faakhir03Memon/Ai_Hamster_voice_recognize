import os
import pickle
from scipy.spatial.distance import cosine
from core.config import LOGS_DIR, VOICE_SIMILARITY_THRESHOLD
from security.encryption import EncryptionManager

MODEL_PATH = LOGS_DIR / "voice_model.enc"

class SpeakerVerifier:
    def __init__(self):
        self.threshold = VOICE_SIMILARITY_THRESHOLD
        self.stored_model = self.load_model()
        
    def load_model(self):
        if os.path.exists(MODEL_PATH):
            with open(MODEL_PATH, "rb") as f:
                encrypted_data = f.read()
            try:
                decrypted_data = EncryptionManager.decrypt_data(encrypted_data)
                return pickle.loads(decrypted_data)
            except Exception as e:
                print(f"[Security] Failed to decrypt model: {e}")
        return None
        
    def save_model(self, model_features):
        data_bytes = pickle.dumps(model_features)
        encrypted_data = EncryptionManager.encrypt_data(data_bytes)
        with open(MODEL_PATH, "wb") as f:
            f.write(encrypted_data)
        self.stored_model = model_features
        
    def verify(self, test_features):
        """Returns (is_match, similarity_score)"""
        if self.stored_model is None or test_features is None:
            return False, 0.0
            
        # Calculate cosine similarity
        distance = cosine(self.stored_model, test_features)
        similarity = 1 - distance
        
        return similarity >= self.threshold, similarity
