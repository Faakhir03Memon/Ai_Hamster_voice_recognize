import imaplib
from PyQt6.QtCore import QThread, pyqtSignal
import time
import traceback

class MailCheckerThread(QThread):
    new_mail_signal = pyqtSignal(int)
    
    def __init__(self, username="", password="", server="imap.gmail.com"):
        super().__init__()
        self.username = username
        self.password = password
        self.server = server
        self._is_running = True
        
    def stop(self):
        self._is_running = False
        self.wait(2000)
        
    def run(self):
        # We will poll every 60 seconds
        while self._is_running:
            if not self.username or not self.password:
                time.sleep(60)
                continue
                
            try:
                mail = imaplib.IMAP4_SSL(self.server)
                mail.login(self.username, self.password)
                mail.select("inbox")
                
                # Search for unread emails
                status, response = mail.search(None, 'UNSEEN')
                
                if status == "OK":
                    unread_ids = response[0].split()
                    if len(unread_ids) > 0:
                        self.new_mail_signal.emit(len(unread_ids))
                        
                mail.logout()
            except Exception as e:
                print(f"[Notifications] Mail check error: {e}")
                
            # Sleep incrementally
            for _ in range(60):
                if not self._is_running:
                    break
                time.sleep(1)
