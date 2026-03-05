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
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                # Force an arbitrary energy threshold so it doesn't wait forever to hear something loud enough
                self.recognizer.energy_threshold = 300 
                self.recognizer.dynamic_energy_threshold = True
                
                while self._is_running:
                    try:
                        if self.mode == "trigger":
                            # Listen for trigger phrase
                            audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=4)
                            try:
                                text = self.recognizer.recognize_google(audio).lower()
                                print(f"[Listener] Heard: '{text}'")
                                if TRIGGER_PHRASE.lower() in text:
                                    print("[Listener] Trigger phrase matched!")
                                    self.trigger_detected.emit()
                                    self.mode = "capture" # Switch to capture mode immediately
                            except sr.UnknownValueError:
                                pass
                            except sr.RequestError as e:
                                print(f"[Listener] API Error: {e}")
                                self.error_occurred.emit(f"API Error: {e}")
                                
                        elif self.mode == "capture":
                            # Record a 3 second clip for biometric matching
                            audio = self.recognizer.listen(source, timeout=2, phrase_time_limit=4)
                            # Convert to numpy float32
                            audio_data = np.frombuffer(audio.get_raw_data(), np.int16).astype(np.float32) / 32768.0
                            self.audio_captured.emit(audio_data, audio.sample_rate)
                            self.mode = "trigger" # Reset after capture
                            
                    except sr.WaitTimeoutError:
                        pass
                    except Exception as e:
                        if self._is_running:
                            traceback.print_exc()
        except Exception as e:
            self.error_occurred.emit(f"Microphone access error: {str(e)}")
