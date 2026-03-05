from PyQt6.QtCore import QThread, pyqtSignal
import time

class MessageCheckerThread(QThread):
    new_message_signal = pyqtSignal(str)
    
    def __init__(self):
        super().__init__()
        self._is_running = True
        
    def stop(self):
        self._is_running = False
        self.wait(2000)
        
    def run(self):
        # API Stub for message checking
        while self._is_running:
            # Randomly trigger a message for prototype / testing purposes
            # In real system this would hit a WhatsApp/Telegram API
            time.sleep(300) # Check every 5 mins
            if self._is_running:
                pass
                # self.new_message_signal.emit("Sample new message received.")
