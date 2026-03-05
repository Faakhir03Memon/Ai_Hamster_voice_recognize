from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout
from PyQt6.QtCore import Qt
from hamster_engine.hamster_view import HamsterView
from core.state_manager import SystemState

class DashboardWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(800, 600)
        self.setStyleSheet("background-color: transparent;")
        
        main_layout = QVBoxLayout(self)
        
        self.title_label = QLabel("Memon Sahab's Dashboard")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet("font-size: 32px; font-weight: bold; color: #39FF14;")
        
        self.content_layout = QHBoxLayout()
        
        # Hamster in the corner
        self.hamster_view = HamsterView()
        self.hamster_view.set_state(SystemState.IDLE)
        self.hamster_view.mascot_label.setStyleSheet("font-size: 80px;")
        
        self.notifications_label = QLabel("Systems Online. No new notifications.")
        self.notifications_label.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.notifications_label.setStyleSheet("font-size: 18px; color: #00F0FF; padding: 20px;")
        
        self.content_layout.addWidget(self.notifications_label, 3)
        self.content_layout.addWidget(self.hamster_view, 1, Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignRight)
        
        main_layout.addWidget(self.title_label)
        main_layout.addLayout(self.content_layout)
