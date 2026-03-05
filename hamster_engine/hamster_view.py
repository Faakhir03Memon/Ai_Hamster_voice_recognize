from PyQt6.QtWidgets import QLabel, QWidget, QVBoxLayout, QGraphicsDropShadowEffect
from PyQt6.QtGui import QPixmap, QColor
from PyQt6.QtCore import Qt, QPropertyAnimation, QRect, QEasingCurve
from core.state_manager import SystemState
from core.config import ASSETS_DIR

class HamsterView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(400, 400)
        
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Mascot Image container
        self.mascot_label = QLabel()
        self.mascot_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.mascot_label.setStyleSheet("background-color: transparent;")
        
        # Load 3D Generated Image
        img_path = str(ASSETS_DIR / "hamster_frames" / "hamster_3d.png")
        self.base_pixmap = QPixmap(img_path).scaled(300, 300, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.mascot_label.setPixmap(self.base_pixmap)
        
        # Add Drop Shadow Glow Effect
        self.glow_effect = QGraphicsDropShadowEffect()
        self.glow_effect.setBlurRadius(30)
        self.glow_effect.setOffset(0, 0)
        self.glow_effect.setColor(QColor("#00F0FF")) # Default Neon Blue
        self.mascot_label.setGraphicsEffect(self.glow_effect)
        
        layout.addWidget(self.mascot_label)
        
        # Define Animations
        self.anim_geometry = QPropertyAnimation(self.mascot_label, b"geometry")
        self.anim_geometry.setDuration(500)
        self.anim_geometry.setEasingCurve(QEasingCurve.Type.InOutSine)
        
    def set_state(self, state: SystemState):
        """Update mascot appearance and glow based on state"""
        self.current_state = state
        
        # Stop any running animations
        self.anim_geometry.stop()
        
        cw, ch = 300, 300 # base size
        
        if state == SystemState.IDLE:
            self.glow_effect.setColor(QColor("#00F0FF"))
            self.glow_effect.setBlurRadius(30)
            self.set_zoom(cw, ch)
            self._start_breathing()
            
        elif state == SystemState.LISTENING:
            self.glow_effect.setColor(QColor("#00F0FF"))
            self.glow_effect.setBlurRadius(60) # Intense glow
            self.set_zoom(cw + 30, ch + 30)
            
        elif state == SystemState.PROCESSING:
            self.glow_effect.setColor(QColor("#39FF14")) # Green processing
            self.glow_effect.setBlurRadius(80)
            self.set_zoom(cw + 10, ch + 10)
            
        elif state == SystemState.SUCCESS:
            self.glow_effect.setColor(QColor("#39FF14"))
            self.glow_effect.setBlurRadius(100)
            self.set_zoom(cw + 40, ch + 40)
            
        elif state == SystemState.WARNING:
            self.glow_effect.setColor(QColor("#FF003C"))
            self.glow_effect.setBlurRadius(80)
            self.set_zoom(cw - 10, ch - 10)
            
        elif state == SystemState.HARD_LOCK:
            self.glow_effect.setColor(QColor("#FF003C"))
            self.glow_effect.setBlurRadius(120)
            self.set_zoom(cw - 20, ch - 20)
            
    def _start_breathing(self):
        """Creates a subtle breathing effect by oscillating the size slightly"""
        if getattr(self, "current_state", None) != SystemState.IDLE:
            return
            
        # We bounce between 300 and 310
        self.anim_geometry.setStartValue(QRect(0, 0, 300, 300))
        self.anim_geometry.setEndValue(QRect(0, 0, 310, 310))
        self.anim_geometry.setDuration(1200) # 1.2s per breath
        
        # When animation finishes, reverse it and run again to create a loop
        if not hasattr(self, "_breathing_connected"):
            self.anim_geometry.finished.connect(self._reverse_breath)
            self._breathing_connected = True
            
        self.is_breathing_in = True
        self._sync_breathing_pixmap(310, 310) # preload largest res
        self.anim_geometry.start()
        
    def _reverse_breath(self):
        if getattr(self, "current_state", None) != SystemState.IDLE:
            return
            
        if self.is_breathing_in:
            self.anim_geometry.setStartValue(QRect(0, 0, 310, 310))
            self.anim_geometry.setEndValue(QRect(0, 0, 300, 300))
            self.is_breathing_in = False
        else:
            self.anim_geometry.setStartValue(QRect(0, 0, 300, 300))
            self.anim_geometry.setEndValue(QRect(0, 0, 310, 310))
            self.is_breathing_in = True
            
        self.anim_geometry.start()
        
    def _sync_breathing_pixmap(self, w, h):
        scaled_pixmap = self.base_pixmap.scaled(w, h, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.mascot_label.setPixmap(scaled_pixmap)

    def set_zoom(self, w, h):
        """Static scaling for non-idle states"""
        scaled_pixmap = self.base_pixmap.scaled(w, h, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.mascot_label.setPixmap(scaled_pixmap)
        self.mascot_label.setFixedSize(w, h)

