
import sys
import random
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QInputDialog, QMessageBox
from PyQt6.QtGui import QPixmap, QPainter, QColor
from PyQt6.QtCore import Qt
from PyQt6.uic import loadUi

class FlagGenerator(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi('task5.ui', self)

        self.pushButton_generate.clicked.connect(self.generate_flag)

    def generate_flag(self):
        num_bands, ok = QInputDialog.getInt(
            self,
            "Количество полос",
            "Введите количество цветных полос (2-10):",
            value=3,
            min=2,
            max=10
        )
        if not ok:
            return

        width, height = 500, 300
        pixmap = QPixmap(width, height)
        pixmap.fill(Qt.GlobalColor.white)

        painter = QPainter(pixmap)
        band_height = height // num_bands

        for i in range(num_bands):
            r = random.randint(0, 255)
            g = random.randint(0, 255)
            b = random.randint(0, 255)
            color = QColor(r, g, b)

            painter.setBrush(color)
            painter.setPen(Qt.PenStyle.NoPen)
            rect = QRect(0, i * band_height, width, band_height)
            painter.drawRect(rect)

        painter.end()

        self.label_flag.setPixmap(pixmap.scaled(
            self.label_flag.size(),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        ))

from PyQt6.QtCore import QRect

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FlagGenerator()
    window.show()
    sys.exit(app.exec())