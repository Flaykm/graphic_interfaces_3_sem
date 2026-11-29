from PyQt5.QtCore import QObject, pyqtSignal


class KelvinConverter(QObject):
    converted = pyqtSignal(float, float)

    def convert(self, value):
        celsius = value - 273.15
        fahrenheit = celsius * 9 / 5 + 32
        self.converted.emit(celsius, fahrenheit)
