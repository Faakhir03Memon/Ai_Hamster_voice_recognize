import pygame
import pyttsx3
from core.config import ASSETS_DIR
from core.state_manager import SystemState
import threading

class SoundEngine:
    def __init__(self):
        try:
            pygame.mixer.init()
        except:
            print("[SoundEngine] Failed to initialize PyGame mixer. Running in silent mode.")
            
        # Initialize TTS
        try:
            self.tts = pyttsx3.init()
            self.tts.setProperty('rate', 160) # slightly slower, more natural pace
            # Set to male/female voice depending on system defaults (index 0 usually masculine/system default)
            voices = self.tts.getProperty('voices')
            if len(voices) > 1:
                self.tts.setProperty('voice', voices[1].id) # often female, sounds more 'AI'
        except Exception as e:
            print(f"[SoundEngine] Failed to initialize TTS: {e}")
            self.tts = None
            
        self.sounds_dir = ASSETS_DIR / "sounds"
        self._load_sounds()
        
    def _load_sounds(self):
        # We try to play sounds if they exist in the directory
        self.sound_map = {
            SystemState.IDLE: self.sounds_dir / "boot.wav",
            SystemState.LISTENING: self.sounds_dir / "hum.wav",
            SystemState.PROCESSING: self.sounds_dir / "scan.wav",
            SystemState.SUCCESS: self.sounds_dir / "success.wav",
            SystemState.WARNING: self.sounds_dir / "alarm.wav",
            SystemState.HARD_LOCK: self.sounds_dir / "alarm.wav",
        }
        
    def speak(self, text):
        """Asynchronously speak a string of text"""
        if not self.tts:
            return
            
        def _say():
            # Initialize a new engine inside the thread to avoid COM context issues on Windows
            local_tts = pyttsx3.init()
            local_tts.setProperty('rate', 160)
            voices = local_tts.getProperty('voices')
            if len(voices) > 1:
                local_tts.setProperty('voice', voices[1].id)
            local_tts.say(text)
            local_tts.runAndWait()
            
        threading.Thread(target=_say, daemon=True).start()
        
    def play_for_state(self, state: SystemState):
        sound_file = self.sound_map.get(state)
        if sound_file and sound_file.exists():
            def play_sound():
                try:
                    sound = pygame.mixer.Sound(str(sound_file))
                    sound.play()
                except Exception as e:
                    print(f"[SoundEngine] Error playing {sound_file}: {e}")
            threading.Thread(target=play_sound, daemon=True).start()
            
        # Trigger TTS for specific states
        if state == SystemState.IDLE:
            self.speak("System Online. Waiting for voice authentication.")
        elif state == SystemState.SUCCESS:
            self.speak("Voice recognized. Access Granted, Memon Sahab.")
        elif state == SystemState.WARNING:
            self.speak("Voice not recognized. Please try again.")
        elif state == SystemState.HARD_LOCK:
            self.speak("Security breach detected. System locked. Camera activated.")
        elif state == SystemState.DASHBOARD:
            self.speak("Welcome to your dashboard.")
