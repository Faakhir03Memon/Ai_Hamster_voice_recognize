from PyQt6.QtWidgets import QMainWindow, QLabel, QVBoxLayout, QWidget, QStackedLayout
from PyQt6.QtCore import Qt
from core.controller import MainController
from core.state_manager import SystemState
from gui.widgets.particle_background import ParticleBackground
from gui.widgets.waveform_widget import WaveformWidget
from hamster_engine.hamster_view import HamsterView
from gui.dashboard import DashboardWidget

class MainWindow(QMainWindow):
    def __init__(self, controller: MainController):
        super().__init__()
        self.controller = controller
        
        self.setWindowTitle("Hamster AI - Memon Sahab Security Assistant")
        self.resize(800, 600)
        self.setStyleSheet("background-color: #0A0A0A; color: #00F0FF;")

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        # ParticleBackground as the base
        self.particle_bg = ParticleBackground(self.central_widget)
        self.particle_bg.setGeometry(0, 0, 800, 600)
        
        # Foreground container holding stacked layout
        self.fg_container = QWidget(self.central_widget)
        self.stacked_layout = QStackedLayout(self.fg_container)
        
        # --- LOCK SCREEN WIDGET ---
        self.lock_widget = QWidget()
        self.lock_layout = QVBoxLayout(self.lock_widget)
        
        self.status_label = QLabel("SYSTEM: BOOTING")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet("font-size: 24px; font-weight: bold; background: transparent;")
        
        self.hamster_view = HamsterView()
        self.waveform = WaveformWidget()
        self.waveform.setFixedHeight(80)
        
        self.lock_layout.addWidget(self.status_label)
        self.lock_layout.addWidget(self.hamster_view, 1, Qt.AlignmentFlag.AlignCenter)
        self.lock_layout.addWidget(self.waveform)
        
        # --- DASHBOARD WIDGET ---
        self.dashboard_widget = DashboardWidget()
        
        self.stacked_layout.addWidget(self.lock_widget)
        self.stacked_layout.addWidget(self.dashboard_widget)
        
        self.fg_container.setGeometry(0, 0, 800, 600)
        
        # Listen to state changes
        self.controller.state_manager.state_changed.connect(self.update_ui_state)
        
    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.particle_bg.setGeometry(0, 0, self.width(), self.height())
        self.fg_container.setGeometry(0, 0, self.width(), self.height())
        
    def update_ui_state(self, new_state: SystemState):
        if new_state == SystemState.DASHBOARD:
            self.stacked_layout.setCurrentWidget(self.dashboard_widget)
            return
            
        self.stacked_layout.setCurrentWidget(self.lock_widget)
        self.status_label.setText(f"SYSTEM STATE: {new_state.name}")
        self.hamster_view.set_state(new_state)
        
        if new_state == SystemState.LISTENING:
            self.waveform.set_active(True, "#00F0FF")
            self.status_label.setText("LISTENING...")
        elif new_state == SystemState.PROCESSING:
            self.waveform.set_active(True, "#39FF14")  # Greenish
            self.status_label.setText("ANALYZING BIOMETRICS...")
        elif new_state == SystemState.SUCCESS:
            self.waveform.set_active(False, "#39FF14")
            self.status_label.setText("ACCESS GRANTED")
            self.status_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #39FF14; background: transparent;")
        elif new_state == SystemState.WARNING or new_state == SystemState.HARD_LOCK:
            self.waveform.set_active(False, "#FF003C")
            self.status_label.setText("ACCESS DENIED" if new_state == SystemState.HARD_LOCK else "UNAUTHORIZED")
            self.status_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #FF003C; background: transparent;")
        else:
            self.waveform.set_active(False, "#00F0FF")
            self.status_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #00F0FF; background: transparent;")
