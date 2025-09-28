import sys
import os
from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox
from PyQt6.uic import loadUi

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi('task1.ui', self)
        self.btnLoad.clicked.connect(self.load_file)
        self.btnSave.clicked.connect(self.save_file)
        self.data = []

    def load_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Выберите текстовый файл", "", "Text files (*.txt)")
        if not path:
            return

        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            parts = content.split()
            numbers = []
            for p in parts:
                try:
                    numbers.append(int(p))
                except ValueError:
                    raise ValueError(f"Неверное число: '{p}'")

            if not numbers:
                raise ValueError("В файле нет чисел")

            self.data = numbers
            self.labelMax.setText(f"Максимум: {max(numbers)}")
            self.labelMin.setText(f"Минимум: {min(numbers)}")
            self.labelAvg.setText(f"Среднее: {sum(numbers)/len(numbers):.2f}")

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Неверный формат файла:\n{str(e)}")

    def save_file(self):
        if not self:
            QMessageBox.warning(self, "Предупреждение", "Нет данных для сохранения")
            return

        path, _ = QFileDialog.getSaveFileName(self, "Сохранить результаты", "", "Text files (*.txt)")
        if not path:
            return

        try:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(f"Максимум: {max(self.data)}\n")
                f.write(f"Минимум: {min(self.data)}\n")
                f.write(f"Среднее: {sum(self.data)/len(self.data):.2f}\n")
            QMessageBox.information(self, "Успех", "Результаты сохранены")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить: {str(e)}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())