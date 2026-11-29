import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QDoubleSpinBox, QVBoxLayout, QFormLayout

from cl1 import CelsiusConverter
from cl2 import FahrenheitConverter
from cl3 import KelvinConverter


class TemperatureWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Конвертер температуры")
        self.setFixedSize(380, 240)

        self.celsiusInput = QDoubleSpinBox()
        self.fahrenheitInput = QDoubleSpinBox()
        self.kelvinInput = QDoubleSpinBox()

        for field in (self.celsiusInput, self.fahrenheitInput, self.kelvinInput):
            field.setRange(-1000000, 1000000)
            field.setDecimals(2)
            field.setSingleStep(1)
            field.setAlignment(Qt.AlignRight)

        self.kelvinInput.setMinimum(0)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        form = QFormLayout()
        form.setAlignment(Qt.AlignCenter)
        form.addRow("Цельсий (°C):", self.celsiusInput)
        form.addRow("Фаренгейт (°F):", self.fahrenheitInput)
        form.addRow("Кельвин (K):", self.kelvinInput)

        layout.addLayout(form)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        self.celsiusConverter = CelsiusConverter()
        self.fahrenheitConverter = FahrenheitConverter()
        self.kelvinConverter = KelvinConverter()

        self.celsiusInput.valueChanged.connect(self.celsiusConverter.convert)
        self.fahrenheitInput.valueChanged.connect(self.fahrenheitConverter.convert)
        self.kelvinInput.valueChanged.connect(self.kelvinConverter.convert)

        self.celsiusConverter.converted.connect(self.updateFromCelsius)
        self.fahrenheitConverter.converted.connect(self.updateFromFahrenheit)
        self.kelvinConverter.converted.connect(self.updateFromKelvin)

        self.celsiusInput.setValue(0)
        self.updateFromCelsius(32, 273.15)

    def updateFromCelsius(self, fahrenheit, kelvin):
        self.fahrenheitInput.blockSignals(True)
        self.kelvinInput.blockSignals(True)

        self.fahrenheitInput.setValue(fahrenheit)
        self.kelvinInput.setValue(kelvin)

        self.fahrenheitInput.blockSignals(False)
        self.kelvinInput.blockSignals(False)

    def updateFromFahrenheit(self, celsius, kelvin):
        self.celsiusInput.blockSignals(True)
        self.kelvinInput.blockSignals(True)

        self.celsiusInput.setValue(celsius)
        self.kelvinInput.setValue(kelvin)

        self.celsiusInput.blockSignals(False)
        self.kelvinInput.blockSignals(False)

    def updateFromKelvin(self, celsius, fahrenheit):
        self.celsiusInput.blockSignals(True)
        self.fahrenheitInput.blockSignals(True)

        self.celsiusInput.setValue(celsius)
        self.fahrenheitInput.setValue(fahrenheit)

        self.celsiusInput.blockSignals(False)
        self.fahrenheitInput.blockSignals(False)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TemperatureWindow()
    window.show()
    sys.exit(app.exec_())
