import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QSlider, QFileDialog, QMessageBox
from PyQt6.QtGui import QPainter, QColor, QPen
from PyQt6.QtCore import Qt, QPoint
from PyQt6 import uic
import math

class LSystem:
    def __init__(self, filename):
        self.axiom = ""
        self.rules = {}
        self.angle = 0
        self.divisions = 0
        self.load_from_file(filename)

    def load_from_file(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                lines = [line.strip() for line in f.readlines() if line.strip()]
            if len(lines) < 3:
                raise ValueError("Файл L-системы должен содержать название, деление и аксиому.")
            # Игнорируем название (первая строка)
            self.divisions = int(lines[1])
            self.axiom = lines[2]
            self.angle = 360 / self.divisions
            self.rules = {}
            for line in lines[3:]:
                parts = line.split()
                if len(parts) >= 2:
                    self.rules[parts[0]] = parts[1]
        except Exception as e:
            raise ValueError(f"Ошибка загрузки L-системы: {str(e)}")

    def generate(self, iterations):
        current = self.axiom
        for _ in range(iterations):
            next_str = ""
            for char in current:
                next_str += self.rules.get(char, char)
            current = next_str
        return current


class LSystemWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.lsystem = None
        self.iteration = 0
        self.generated_string = ""
        self.path = []

    def set_lsystem(self, lsystem):
        self.lsystem = lsystem
        self.iteration = 0
        self.generate_path()
        self.update()

    def set_iteration(self, iteration):
        if self.lsystem:
            self.iteration = iteration
            self.generate_path()
            self.update()

    def generate_path(self):
        if not self.lsystem:
            self.path = []
            return

        self.generated_string = self.lsystem.generate(self.iteration)
        path = []
        x, y = 0.0, 0.0
        angle = -90  # Начальный угол (вниз)
        step = 5.0
        stack = []

        for command in self.generated_string:
            if command in 'FfGgHh':
                # Рисуем линию
                rad = math.radians(angle)
                new_x = x + step * math.cos(rad)
                new_y = y + step * math.sin(rad)
                path.append((QPoint(int(x), int(y)), QPoint(int(new_x), int(new_y))))
                x, y = new_x, new_y
            elif command == '+':
                angle += self.lsystem.angle
            elif command == '-':
                angle -= self.lsystem.angle
            elif command == '[':
                stack.append((x, y, angle))
            elif command == ']':
                if stack:
                    x, y, angle = stack.pop()

        self.path = path

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.translate(self.width() // 2, self.height() // 2)
        painter.setPen(QPen(QColor(255, 255, 255), 1))

        for start, end in self.path:
            painter.drawLine(start, end)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('task8.ui', self)

        self.lsystem_widget = LSystemWidget()
        self.verticalLayout.addWidget(self.lsystem_widget)

        self.loadButton.clicked.connect(self.load_lsystem)
        self.iterationSlider.valueChanged.connect(self.lsystem_widget.set_iteration)

    def load_lsystem(self):
        filename, _ = QFileDialog.getOpenFileName(self, "Открыть файл L-системы", "", "Текстовые файлы (*.txt);;Все файлы (*)")
        if filename:
            try:
                lsystem = LSystem(filename)
                self.lsystem_widget.set_lsystem(lsystem)
                self.iterationSlider.setMaximum(5)  # Ограничиваем для примера
                self.iterationSlider.setValue(0)
            except ValueError as e:
                QMessageBox.critical(self, "Ошибка", str(e))
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Неизвестная ошибка: {str(e)}")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())