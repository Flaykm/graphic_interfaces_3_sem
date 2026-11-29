from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout
from PyQt5.QtGui import QPixmap, QPainter, QColor
from PyQt5.QtCore import Qt

# Создаем класс окна
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Лабораторная работа №1')
        self.setGeometry(300, 200, 500, 350)

        self.label = QLabel('Квиз')
        self.label.setAlignment(Qt.AlignCenter)

        self.button = QPushButton('Кто проживает на дне океана?')
        self.button.clicked.connect(self.show_image)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.button)
        self.setLayout(layout)

    def show_image(self):
        pixmap = QPixmap('spunge_bob.jpg')

        pixmap = pixmap.scaled(
            400,
            250,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )

        self.label.setText('')
        self.label.setPixmap(pixmap)
        self.label.setAlignment(Qt.AlignCenter)

if __name__ == '__main__':

    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    
    window = MainWindow()
    window.show()
    app.exec_()