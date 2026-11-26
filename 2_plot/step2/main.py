import sys
import numpy as np
from PySide6 import QtWidgets, QtCore
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QIODevice, Slot
import pyqtgraph as pg    # если стоят и pyqt6 и pyside6, то этот импорт должен быть ниже pyside6

pg.setConfigOption('background', 'w')
pg.setConfigOption('foreground', 'k')

class ExampleApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        loader.registerCustomWidget(pg.PlotWidget)
        file = QFile('design.ui')
        file.open(QIODevice.ReadOnly)
        self.ui = loader.load(file, self)
        file.close()
        self.setCentralWidget(self.ui.centralWidget())
        QtCore.QMetaObject.connectSlotsByName(self)
        self.data = np.random.default_rng().normal(size=10)  # 10 точек по Гауссу
        self.curve = self.ui.canvas.plot(self.data, pen=(31, 119, 180))


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = ExampleApp()
    window.show()
    sys.exit(app.exec())
