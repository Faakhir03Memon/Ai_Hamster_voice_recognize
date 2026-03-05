from core.config import MAX_VOICE_ATTEMPTS, MAX_PASSWORD_ATTEMPTS

class AttemptManager:
    def __init__(self):
        self.voice_attempts = 0
        self.password_attempts = 0
        
    def record_voice_failure(self):
        self.voice_attempts += 1
        return self.voice_attempts >= MAX_VOICE_ATTEMPTS
        
    def record_password_failure(self):
        self.password_attempts += 1
        return self.password_attempts >= MAX_PASSWORD_ATTEMPTS
        
    def reset_attempts(self):
        self.voice_attempts = 0
        self.password_attempts = 0
