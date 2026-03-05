from PyQt6.QtCore import QThread, pyqtSignal
import speech_recognition as sr
import numpy as np
from core.config import TRIGGER_PHRASE
import traceback

class LiveListenerThread(QThread):
    # Signals
    trigger_detected = pyqtSignal()
    audio_captured = pyqtSignal(np.ndarray, int)
    error_occurred = pyqtSignal(str)
    
    def __init__(self, mode="trigger"):
        super().__init__()
        self.mode = mode # "trigger" to listen for phrase, "capture" to capture voice snippet
        self.recognizer = sr.Recognizer()
        self._is_running = True
        
    def stop(self):
        self._is_running = False
        self.wait(2000)
        
    def run(self):
        try:
            with sr.Microphone() as source:
                # Minimal calibration
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                # Extremely sensitive threshold to ensure it picks up any speech
                self.recognizer.energy_threshold = 150
                self.recognizer.dynamic_energy_threshold = False
                
                print("[Listener] Microphone initialized and listening...")
                
                while self._is_running:
                    try:
                        if self.mode == "trigger":
                            # Use short timeouts so it doesn't get stuck indefinitely
                            audio = self.recognizer.listen(source, timeout=1.5, phrase_time_limit=3)
                            try:
                                # Using en-IN to better recognize South Asian accents for "Memon Sahab"
                                text = self.recognizer.recognize_google(audio, language="en-IN").lower()
                                print(f"[Listener] Heard text: '{text}'")
                                
                                import difflib
                                target = "memon sahab here"
                                # Calculate similarity ratio (0.0 to 1.0)
                                similarity = difflib.SequenceMatcher(None, target, text).ratio()
                                print(f"[Listener] Phrase Similarity: {similarity*100:.1f}%")
                                
                                # If it's even 40% similar, we count it as a trigger.
                                # This handles massive spelling mistakes by the Google AI (e.g. "lemon saab hair")
                                if similarity >= 0.40 or "memon" in text or "sahab" in text:
                                    print("[Listener] Trigger phrase accurately matched! Moving to Biometric Capture.")
                                    self.trigger_detected.emit()
                                    self.mode = "capture"
                                else:
                                    print("[Listener] Ignored voice (Not the master phrase).")
                                    
                            except sr.UnknownValueError:
                                # It heard audio/noise but couldn't understand the exact words
                                pass
                            except sr.RequestError as e:
                                print(f"[Listener] API Error: {e}")
                                
                        elif self.mode == "capture":
                            print("[Listener] Recording biometric sample (say something)...")
                            # Record a 3 second clip for biometric matching
                            audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=3)
                            audio_data = np.frombuffer(audio.get_raw_data(), np.int16).astype(np.float32) / 32768.0
                            print("[Listener] Captured biometric sample.")
                            self.audio_captured.emit(audio_data, audio.sample_rate)
                            self.mode = "trigger"
                            
                    except sr.WaitTimeoutError:
                        # Normal when no speech is detected after timeout
                        pass
                    except Exception as e:
                        if self._is_running:
                            traceback.print_exc()
        except Exception as e:
            self.error_occurred.emit(f"Microphone access error: {str(e)}")
