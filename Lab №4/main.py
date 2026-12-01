import os
import sys
from PyQt5.QtCore import QObject, QTimer, pyqtProperty, pyqtSignal
from PyQt5.QtWidgets import QApplication
from PyQt5.QtQml import QQmlApplicationEngine


class Interface(QObject):
    saveRequested = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.saveCanvas)
        self._fileName = os.path.join(os.path.dirname(os.path.abspath(__file__)), "canvas.png")

    @pyqtProperty(str)
    def fileName(self):
        return self._fileName

    def saveCanvas(self):
        self.saveRequested.emit()

    def startAutoSave(self):
        self.timer.start(5000)


if __name__ == '__main__':
    app = QApplication(sys.argv)

    interface = Interface()
    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty("_backend", interface)

    engine.load("mainWindow.qml")

    if not engine.rootObjects():
        print("Ошибка: Не удалось загрузить QML файл!")
        sys.exit(-1)

    interface.startAutoSave()
    sys.exit(app.exec())
