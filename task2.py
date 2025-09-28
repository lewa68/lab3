import sys
import os 
from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox
from PyQt6.QtGui import QAction
from PyQt6.uic import loadUi

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi('task2.ui', self)
        self.current_file = None

        self.actionNew.triggered.connect(self.new_file)
        self.actionOpen.triggered.connect(self.open_file)
        self.actionSave.triggered.connect(self.save_file)

    def new_file(self):
        if self.textEdit.toPlainText().strip():
            reply = QMessageBox.question(self, "Подтверждение", "Сохранить изменения?")
            if reply == QMessageBox.StandardButton.Yes:
                self.save_file()
            elif reply == QMessageBox.StandardButton.Cancel:
                return
        self.textEdit.clear()
        self.current_file = None
        self.setWindowTitle("Редактор - Новый файл")

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Открыть файл", "", "Text files (*.txt);;All files (*)")
        if not path:
            return
        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            self.textEdit.setPlainText(content)
            self.current_file = path
            self.setWindowTitle(f"Редактор - {os.path.basename(path)}")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось открыть файл: {str(e)}")

    def save_file(self):
        if not self.current_file:
            return self.save_as_file()
        try:
            with open(self.current_file, 'w', encoding='utf-8') as f:
                f.write(self.textEdit.toPlainText())
            QMessageBox.information(self, "Успех", "Файл сохранён")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить: {str(e)}")

    def save_as_file(self):
        path, _ = QFileDialog.getSaveFileName(self, "Сохранить как", "", "Text files (*.txt);;All files (*)")
        if not path:
            return
        if not path.endswith('.txt'):
            path += '.txt'
        try:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(self.textEdit.toPlainText())
            self.current_file = path
            self.setWindowTitle(f"Редактор - {os.path.basename(path)}")
            QMessageBox.information(self, "Успех", "Файл сохранён")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить: {str(e)}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())