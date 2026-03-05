from enum import Enum, auto
from PyQt6.QtCore import QObject, pyqtSignal

class SystemState(Enum):
    IDLE = auto()          # Default Lock Mode
    LISTENING = auto()     # Auth Mode
    PROCESSING = auto()    # Processing voice
    SUCCESS = auto()       # Access Granted
    WARNING = auto()       # Warning / Try Again
    MANUAL_MODE = auto()   # Password fallback
    HARD_LOCK = auto()     # Locked out
    DASHBOARD = auto()     # Assistant Mode

class StateManager(QObject):
    state_changed = pyqtSignal(SystemState)
    
    def __init__(self):
        super().__init__()
        self._current_state = SystemState.IDLE
        
    @property
    def current_state(self):
        return self._current_state
        
    def transition_to(self, new_state: SystemState, force=False):
        if self._current_state != new_state or force:
            self._current_state = new_state
            self.state_changed.emit(self._current_state)
