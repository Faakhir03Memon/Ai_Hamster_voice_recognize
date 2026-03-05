import sys
from PyQt6.QtWidgets import QApplication
from core.config import ensure_directories
from core.controller import MainController
from gui.main_window import MainWindow

def main():
    ensure_directories()
    
    app = QApplication(sys.argv)
    
    # Initialize controller
    controller = MainController()
    
    # Initialize UI
    window = MainWindow(controller)
    window.show()
    
    # Boot system
    controller.start_system()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
