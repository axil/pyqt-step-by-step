import sys
import numpy as np
import pyqtgraph as pg
from PySide6 import QtWidgets, QtCore
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QIODevice, Slot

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
        y = np.random.default_rng().normal(size=10)  # 10 точек по Гауссу
        self.curve = self.ui.canvas.plot(y, pen=(31, 119, 180))

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = ExampleApp()
    window.show()
    sys.exit(app.exec())
