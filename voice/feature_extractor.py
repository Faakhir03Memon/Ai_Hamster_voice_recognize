import librosa
import numpy as np

class FeatureExtractor:
    @staticmethod
    def extract_features(audio_data, sr=22050):
        """
        Extracts MFCC, Chroma, Spectral Centroid, ZCR, and RMS features.
        """
        if audio_data is None or len(audio_data) == 0:
            return None
            
        # Extract features
        mfccs = librosa.feature.mfcc(y=audio_data, sr=sr, n_mfcc=13)
        chroma = librosa.feature.chroma_stft(y=audio_data, sr=sr)
        centroid = librosa.feature.spectral_centroid(y=audio_data, sr=sr)
        zcr = librosa.feature.zero_crossing_rate(audio_data)
        rms = librosa.feature.rms(y=audio_data)
        
        # Aggregate (mean over time axis)
        features = np.concatenate([
            np.mean(mfccs, axis=1),
            np.mean(chroma, axis=1),
            np.mean(centroid, axis=1),
            np.mean(zcr, axis=1),
            np.mean(rms, axis=1)
        ])
        
        # Normalize features
        norm = np.linalg.norm(features)
        if norm > 0:
            features = features / norm
            
        return features

    @staticmethod
    def load_audio(filepath):
        y, sr = librosa.load(filepath, sr=22050)
        return y, sr
