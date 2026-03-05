from PyQt6.QtCore import QObject, pyqtSlot
from core.state_manager import StateManager, SystemState
from core.sound_engine import SoundEngine
from voice.live_listener import LiveListenerThread
from voice.speaker_verifier import SpeakerVerifier
from voice.feature_extractor import FeatureExtractor
from voice.anti_spoof import AntiSpoofingEngine
from security.attempt_manager import AttemptManager
from security.intruder_capture import IntruderCapture
from notifications.mail_checker import MailCheckerThread
from notifications.message_checker import MessageCheckerThread

class MainController(QObject):
    def __init__(self):
        super().__init__()
        self.state_manager = StateManager()
        self.state_manager.state_changed.connect(self.on_state_changed)
        
        self.sound_engine = SoundEngine()
        self.attempt_manager = AttemptManager()
        self.speaker_verifier = SpeakerVerifier()
        
        # Audio thread
        self.listener_thread = LiveListenerThread()
        self.listener_thread.trigger_detected.connect(self.on_trigger_detected)
        self.listener_thread.audio_captured.connect(self.on_audio_captured)
        
        # Notification Threads
        self.mail_checker = MailCheckerThread()
        self.message_checker = MessageCheckerThread()
        
    def start_system(self):
        print("[System] Booting Hamster AI...")
        self.state_manager.transition_to(SystemState.IDLE, force=True)
        if self.speaker_verifier.stored_model is None:
            print("\n[Warning] No voice model found! Please run 'python voice/enrollment.py' first.")
        self.listener_thread.start()
        
    @pyqtSlot(SystemState)
    def on_state_changed(self, new_state: SystemState):
        self.sound_engine.play_for_state(new_state)
        print(f"[State Changed] -> {new_state.name}")
        
        if new_state == SystemState.HARD_LOCK:
            IntruderCapture.capture_snapshot()
            
        elif new_state == SystemState.DASHBOARD:
            self.mail_checker.start()
            self.message_checker.start()
            
    @pyqtSlot()
    def on_trigger_detected(self):
        if self.state_manager.current_state in [SystemState.IDLE, SystemState.WARNING]:
            self.state_manager.transition_to(SystemState.LISTENING)
            
    @pyqtSlot(object, int)
    def on_audio_captured(self, audio_data, sr_rate):
        if self.state_manager.current_state != SystemState.LISTENING:
            return
            
        self.state_manager.transition_to(SystemState.PROCESSING)
        
        # 1. Anti Spoofing Check
        if not AntiSpoofingEngine.is_genuine(audio_data):
            print("[Security] Anti-spoofing check failed.")
            self.handle_failure()
            return
            
        # 2. Extract Features
        features = FeatureExtractor.extract_features(audio_data, sr=sr_rate)
        
        # 3. Verify Speaker
        is_match, score = self.speaker_verifier.verify(features)
        print(f"[Biometric] Verification Score: {score:.3f}")
        
        if is_match:
            self.attempt_manager.reset_attempts()
            self.state_manager.transition_to(SystemState.SUCCESS)
            
            # Transition to dashboard after 2 seconds
            import threading, time
            def to_dash():
                time.sleep(2)
                self.state_manager.transition_to(SystemState.DASHBOARD)
            threading.Thread(target=to_dash, daemon=True).start()
        else:
            self.handle_failure()
            
    def handle_failure(self):
        if self.attempt_manager.record_voice_failure():
            # Normally falls back to manual mode password, skipping directly to lock for dummy
            if self.attempt_manager.record_password_failure():
                self.state_manager.transition_to(SystemState.HARD_LOCK)
            else:
                self.state_manager.transition_to(SystemState.MANUAL_MODE)
        else:
            self.state_manager.transition_to(SystemState.WARNING)
            
            import threading, time
            def to_idle():
                time.sleep(2)
                if self.state_manager.current_state == SystemState.WARNING:
                    self.state_manager.transition_to(SystemState.IDLE)
            threading.Thread(target=to_idle, daemon=True).start()
