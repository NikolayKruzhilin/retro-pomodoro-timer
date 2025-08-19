import sys
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPainter, QColor, QFont, QPen
from PyQt5.QtWidgets import QApplication, QWidget

class DigitsOnlyTimer(QWidget):
    def __init__(self):
        super().__init__()
        # Fully transparent and frameless
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.resize(420, 180)
        self.duration = 15 * 60  # 15 minutes in seconds
        self.time_left = self.duration
        self.timer_running = False
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_timer)
        self.is_moving = False
        self.offset = None

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Draw only green digital numbers (no background, no border)
        minutes = self.time_left // 60
        seconds = self.time_left % 60
        time_str = "{:02}:{:02}".format(minutes, seconds)

        font_size = min(self.height(), self.width() // 4)
        font = QFont("DS-Digital", font_size, QFont.Bold)
        font.setStyleHint(QFont.Monospace)
        painter.setFont(font)
        pen = QPen(QColor(0, 255, 80))
        pen.setWidth(5)
        painter.setPen(pen)
        painter.drawText(self.rect(), Qt.AlignCenter, time_str)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            # Start/pause timer on left click
            if not self.timer_running and self.time_left > 0:
                self.timer.start(1000)
                self.timer_running = True
            else:
                self.timer.stop()
                self.timer_running = False
            self.is_moving = True
            self.offset = event.pos()

    def mouseMoveEvent(self, event):
        if self.is_moving and self.offset:
            self.move(event.globalPos() - self.offset)

    def mouseReleaseEvent(self, event):
        self.is_moving = False

    def update_timer(self):
        if self.time_left > 0:
            self.time_left -= 1
            self.update()
        else:
            self.timer.stop()
            self.timer_running = False
            self.update()

    def keyPressEvent(self, event):
        # Press 'R' to reset timer
        if event.key() == Qt.Key_R:
            self.time_left = self.duration
            self.update()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # For best results, install the "DS-Digital" font for true retro look, fallback to system monospace if unavailable
    clock = DigitsOnlyTimer()
    clock.show()
    sys.exit(app.exec_())