from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QColor
from PyQt6.QtCore import Qt, QTimer
import random

class WaveformWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(100)
        self.levels = [0] * 20
        self.active = False
        self.color = QColor("#00F0FF") # Default Neon Blue
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_levels)
        self.timer.start(50)
        
    def set_active(self, active: bool, color_hex: str = "#00F0FF"):
        self.active = active
        self.color = QColor(color_hex)
        
    def update_levels(self):
        if self.active:
            self.levels = [random.uniform(10, self.height() * 0.8) for _ in range(20)]
        else:
            self.levels = [max(0, l - 5) for l in self.levels]
        self.update()
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        w, h = self.width(), self.height()
        bar_width = w / len(self.levels)
        
        painter.setBrush(self.color)
        from PyQt6.QtGui import QPen
        painter.setPen(QPen(Qt.PenStyle.NoPen))
        
        for i, level in enumerate(self.levels):
            x = i * bar_width
            y = (h - level) / 2
            painter.drawRect(int(x + 2), int(y), int(bar_width - 4), int(level))
