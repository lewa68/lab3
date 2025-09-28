import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox
from PyQt6.QtGui import QPixmap, QImage, QPainter, QColor, QTransform, QBrush
from PyQt6.QtCore import Qt, QRect
from PyQt6.uic import loadUi

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi('task3.ui', self)
        self.original_image = None
        self.angle = 0
        self.btnLoad.clicked.connect(self.load_image)
        self.btnRotateLeft.clicked.connect(lambda: self.rotate(-90))
        self.btnRotateRight.clicked.connect(lambda: self.rotate(90))
        self.rbRed.toggled.connect(self.apply_filter)
        self.rbGreen.toggled.connect(self.apply_filter)
        self.rbBlue.toggled.connect(self.apply_filter)
        self.rbOriginal.toggled.connect(self.apply_filter)

    def load_image(self):
        path, _ = QFileDialog.getOpenFileName(self, "Выберите изображение", "", "Images (*.png *.jpg *.jpeg *.bmp)")
        if not path:
            return

        try:
            pixmap = QPixmap(path)
            if pixmap.width() != pixmap.height():
                QMessageBox.warning(self, "Предупреждение", "Изображение должно быть квадратным!")
                return
            self.original_image = pixmap.toImage()
            self.angle = 0
            self.apply_filter()
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить изображение: {e}")

    def rotate(self, degrees):
        if not self.original_image:
            return
        self.angle += degrees
        self.apply_filter()

    def apply_filter(self):
        if not self.original_image:
            return

        img = self.original_image.convertToFormat(QImage.Format.Format_RGBA8888)

        if self.rbRed.isChecked():
            for y in range(img.height()):
                for x in range(img.width()):
                    color = img.pixelColor(x, y)
                    color.setGreen(0)
                    color.setBlue(0)
                    img.setPixelColor(x, y, color)
        elif self.rbGreen.isChecked():
            for y in range(img.height()):
                for x in range(img.width()):
                    color = img.pixelColor(x, y)
                    color.setRed(0)
                    color.setBlue(0)
                    img.setPixelColor(x, y, color)
        elif self.rbBlue.isChecked():
            for y in range(img.height()):
                for x in range(img.width()):
                    color = img.pixelColor(x, y)
                    color.setRed(0)
                    color.setGreen(0)
                    img.setPixelColor(x, y, color)

        if self.angle != 0:
            transform = QTransform().rotate(self.angle)
            img = img.transformed(transform, Qt.TransformationMode.SmoothTransformation)

        pixmap = QPixmap.fromImage(img)
        self.labelImage.setPixmap(pixmap.scaled(self.labelImage.size(), Qt.AspectRatioMode.KeepAspectRatio))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())