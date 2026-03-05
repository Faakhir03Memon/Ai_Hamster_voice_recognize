from PyQt6.QtCore import QObject, pyqtSlot
from core.state_manager import StateManager, SystemState

class MainController(QObject):
    def __init__(self):
        super().__init__()
        self.state_manager = StateManager()
        self.state_manager.state_changed.connect(self.on_state_changed)
        
        # We will initialize voice engine, UI manager, and security manager here later
        
    def start_system(self):
        print("[System] Booting Hamster AI...")
        self.state_manager.transition_to(SystemState.IDLE)
        
    @pyqtSlot(SystemState)
    def on_state_changed(self, new_state: SystemState):
        print(f"[State Changed] -> {new_state.name}")
        # Routing logic based on state changes goes here
