from PyQt6.QtWidgets import QMainWindow, QLabel, QVBoxLayout, QWidget
from PyQt6.QtCore import Qt
from core.controller import MainController

class MainWindow(QMainWindow):
    def __init__(self, controller: MainController):
        super().__init__()
        self.controller = controller
        
        self.setWindowTitle("Hamster AI - Memon Sahab Security Assistant")
        # For testing purposes, standard window. Later we make it Frameless + Fullscreen.
        # self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        # self.showFullScreen()
        self.resize(800, 600)
        self.setStyleSheet("background-color: #0A0A0A; color: #00F0FF;")

        container = QWidget()
        layout = QVBoxLayout(container)
        
        self.status_label = QLabel("SYSTEM: BOOTING")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet("font-size: 24px; font-weight: bold;")
        
        layout.addWidget(self.status_label)
        self.setCentralWidget(container)
        
        # Listen to state changes
        self.controller.state_manager.state_changed.connect(self.update_ui_state)
        
    def update_ui_state(self, new_state):
        self.status_label.setText(f"SYSTEM STATE:\n{new_state.name}")
