from PyQt6.QtWidgets import QLabel, QWidget, QVBoxLayout
from PyQt6.QtCore import Qt
from core.state_manager import SystemState

class HamsterView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(300, 300)
        
        layout = QVBoxLayout(self)
        self.mascot_label = QLabel("🐹")
        self.mascot_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.mascot_label.setStyleSheet("font-size: 150px; background-color: transparent;")
        
        layout.addWidget(self.mascot_label)
        self.setLayout(layout)
        
    def set_state(self, state: SystemState):
        """Update mascot appearance based on state"""
        if state == SystemState.IDLE:
            self.mascot_label.setText("🐹") # Idle
        elif state == SystemState.LISTENING:
            self.mascot_label.setText("🐭") # Listening
        elif state == SystemState.PROCESSING:
            self.mascot_label.setText("🐹🧮") # Analyzing
        elif state == SystemState.SUCCESS:
            self.mascot_label.setText("🐹✅") # Happy
        elif state == SystemState.WARNING:
            self.mascot_label.setText("🐹❓") # Confused
        elif state == SystemState.HARD_LOCK:
            self.mascot_label.setText("🐹🛑") # Locked
