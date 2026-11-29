from PyQt5.QtCore import QObject, pyqtSignal


class FahrenheitConverter(QObject):
    converted = pyqtSignal(float, float)

    def convert(self, value):
        celsius = (value - 32) * 5 / 9
        kelvin = celsius + 273.15
        self.converted.emit(celsius, kelvin)
