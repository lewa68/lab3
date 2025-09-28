import sys
import os
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QSlider, QVBoxLayout, QWidget, QFileDialog
from PyQt6.QtGui import QPixmap, QImage, QPainter, QColor
from PyQt6.QtCore import Qt
from PyQt6.uic import loadUi

class ImageAlphaController(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi('task4.ui', self)

        self.pixmap = None
        self.original_image = None

        self.pushButton_open.clicked.connect(self.open_image)
        self.horizontalSlider_alpha.valueChanged.connect(self.update_alpha)

        self.horizontalSlider_alpha.setValue(255)
        self.update_alpha(255)

    def open_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Открыть изображение",
            "",
            "Изображения (*.png *.jpg *.jpeg *.bmp *.gif)"
        )
        if not file_path:
            return

        # Загружаем изображение
        self.original_image = QImage(file_path)
        if self.original_image.isNull():
            self.label.setText("Ошибка: невозможно загрузить изображение.")
            return

        self.pixmap = QPixmap.fromImage(self.original_image)
        self.update_alpha(self.horizontalSlider_alpha.value())

    def update_alpha(self, alpha_value):
        if self.original_image is None:
            return

        image = self.original_image.copy()
        painter = QPainter(image)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_DestinationIn)

        mask = QImage(image.size(), QImage.Format.Format_Alpha8)
        mask.fill(alpha_value)
        painter.drawImage(0, 0, mask)
        painter.end()

        self.pixmap = QPixmap.fromImage(image)
        self.label.setPixmap(self.pixmap.scaled(
            self.label.size(),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        ))

        percent = int((alpha_value / 255) * 100)
        self.label_alpha_value.setText(f"Прозрачность: {percent}%")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ImageAlphaController()
    window.show()
    sys.exit(app.exec())