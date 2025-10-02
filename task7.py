import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton
from PyQt6.QtMultimedia import QSoundEffect
from PyQt6.QtCore import Qt, QUrl
from PyQt6 import uic
import os

class PianoWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.notes = {
            'A3': 'saxophone_A3_1_forte_normal.wav',
            'A4': 'saxophone_A4_1_forte_normal.wav',
            'A5': 'saxophone_A5_1_forte_normal.wav',
            'As3': 'saxophone_As3_1_forte_normal.wav',
            'As4': 'saxophone_As4_1_forte_normal.wav',
            'As5': 'saxophone_As5_1_forte_normal.wav',
            'B3': 'saxophone_B3_1_forte_normal.wav'
        }
        self.sounds = {}
        self.load_sounds()
        self.init_ui()

    def load_sounds(self):
        sounds_dir = "sounds"
        for note, filename in self.notes.items():
            full_path = os.path.join(sounds_dir, filename)
            if os.path.exists(full_path):
                sound = QSoundEffect(self)
                sound.setSource(QUrl.fromLocalFile(full_path))
                self.sounds[note] = sound
            else:
                print(f"Файл {full_path} не найден. Звук для ноты {note} не будет воспроизводиться.")

    def init_ui(self):
        layout = QHBoxLayout(self)
        for note in sorted(self.notes.keys()):
            btn = QPushButton(note, self)
            btn.setMinimumSize(50, 150)
            btn.setMaximumSize(50, 150)
            btn.clicked.connect(lambda _, n=note: self.play_note(n))
            layout.addWidget(btn)

    def play_note(self, note):
        sound = self.sounds.get(note)
        if sound and sound.isPlaying():
            sound.stop()
        if sound:
            sound.play()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Фортепиано")
        self.setGeometry(100, 100, 400, 200)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        self.piano = PianoWidget()
        layout.addWidget(self.piano)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())