import pygame
from core.config import ASSETS_DIR
from core.state_manager import SystemState
import threading

class SoundEngine:
    def __init__(self):
        try:
            pygame.mixer.init()
        except:
            print("[SoundEngine] Failed to initialize PyGame mixer. Running in silent mode.")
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
