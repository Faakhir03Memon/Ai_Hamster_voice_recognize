import sys
import os
import time
import numpy as np
import speech_recognition as sr

# Add project root to sys.path to resolve absolute imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from voice.feature_extractor import FeatureExtractor
from voice.speaker_verifier import SpeakerVerifier

def run_enrollment():
    print("=== Hamster AI Voice Enrollment ===")
    print("We will record 5 samples of you saying the trigger phrase.")
    
    recognizer = sr.Recognizer()
    extractor = FeatureExtractor()
    verifier = SpeakerVerifier()
    
    features_list = []
    
    try:
        with sr.Microphone() as source:
            print("Adjusting for ambient noise... Shh.")
            recognizer.adjust_for_ambient_noise(source, duration=2)
            
            for i in range(1, 6):
                print(f"\n[Sample {i}/5] Please say: 'Memon Sahab Here'")
                try:
                    audio = recognizer.listen(source, timeout=10, phrase_time_limit=5)
                    print("Processing sample...")
                    audio_data = np.frombuffer(audio.get_raw_data(), np.int16).astype(np.float32) / 32768.0
                    sr_rate = audio.sample_rate
                    
                    features = extractor.extract_features(audio_data, sr=sr_rate)
                    if features is not None:
                        features_list.append(features)
                        print("Sample captured successfully.")
                    else:
                        print("Failed to extract features.")
                except Exception as e:
                    print(f"Error capturing sample: {e}")
                    
                time.sleep(1)
    except Exception as e:
        print(f"Failed to access microphone: {e}")
        return
            
    if len(features_list) >= 3:
        # Average the features
        avg_features = np.mean(features_list, axis=0)
        norm = np.linalg.norm(avg_features)
        if norm > 0:
            avg_features = avg_features / norm
            
        verifier.save_model(avg_features)
        print("\n=== Enrollment Complete ===")
        print("Your voice model has been securely stored.")
    else:
        print("\nEnrollment failed. Not enough valid samples.")

if __name__ == "__main__":
    run_enrollment()
