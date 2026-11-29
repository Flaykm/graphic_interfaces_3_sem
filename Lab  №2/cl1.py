from PyQt5.QtCore import QObject, pyqtSignal


class CelsiusConverter(QObject):
    converted = pyqtSignal(float, float)

    def convert(self, value):
        fahrenheit = value * 9 / 5 + 32
        kelvin = value + 273.15
        self.converted.emit(fahrenheit, kelvin)
