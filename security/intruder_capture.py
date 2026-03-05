import cv2
import time
from core.config import INTRUDER_LOGS_DIR

class IntruderCapture:
    @staticmethod
    def capture_snapshot():
        """
        Activates the camera, captures a frame, saves it to the logs/intruder dir,
        and returns the filepath.
        """
        try:
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                print("[Security] Error: Could not open webcam.")
                return None
                
            # Allow camera to warm up
            time.sleep(1)
            ret, frame = cap.read()
            cap.release()
            
            if ret:
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                filename = f"intruder_{timestamp}.jpg"
                filepath = INTRUDER_LOGS_DIR / filename
                cv2.imwrite(str(filepath), frame)
                
                # Append to log file
                log_path = INTRUDER_LOGS_DIR / "intruder_log.txt"
                with open(log_path, "a") as f:
                    f.write(f"[{timestamp}] Unauthorized attempt detected. Image: {filename}\n")
                    
                print(f"[Security] Intruder captured: {filename}")
                return str(filepath)
            else:
                print("[Security] Error: Failed to capture frame.")
                return None
        except Exception as e:
            print(f"[Security] Camera Error: {e}")
            return None
