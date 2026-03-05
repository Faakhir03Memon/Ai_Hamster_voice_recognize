import random
from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QColor
from PyQt6.QtCore import QTimer, QPointF, Qt

class Particle:
    def __init__(self, w, h):
        self.x = random.randint(0, w)
        self.y = random.randint(0, h)
        self.vx = random.uniform(-0.5, 0.5)
        self.vy = random.uniform(-0.5, -1.5)
        self.radius = random.uniform(1, 3)
        self.alpha = random.randint(50, 150)

    def update(self, w, h):
        self.x += self.vx
        self.y += self.vy
        
        # Reset if out of bounds
        if self.y < 0:
            self.y = h
            self.x = random.randint(0, w)
        if self.x < 0 or self.x > w:
            self.vx *= -1

class ParticleBackground(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.particles = []
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_particles)
        self.timer.start(30) # ~30fps

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.init_particles()

    def init_particles(self):
        w, h = self.width(), self.height()
        if w == 0 or h == 0: return
        self.particles = [Particle(w, h) for _ in range(50)]

    def update_particles(self):
        w, h = self.width(), self.height()
        if w == 0 or h == 0: return
        for p in self.particles:
            p.update(w, h)
        self.update() # trigger paintEvent

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        for p in self.particles:
            # Neon blue particles
            color = QColor(0, 240, 255, p.alpha)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(color)
            painter.drawEllipse(QPointF(p.x, p.y), p.radius, p.radius)
