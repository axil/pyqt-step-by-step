import sys
from PySide6 import QtWidgets, QtCore
from PySide6.QtUiTools import QUiLoader

class ExampleApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        file = QtCore.QFile('design.ui')
        file.open(QtCore.QIODevice.ReadOnly)
        self.ui = loader.load(file, self)
        file.close()
        self.setCentralWidget(self.ui.centralWidget())

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    app.setStyle(QtWidgets.QStyleFactory.create('Fusion'))   # Более современная тема оформления
    app.setPalette(QtWidgets.QApplication.style().standardPalette())  # Берём цвета из темы оформления
    window = ExampleApp()
    window.show()
    sys.exit(app.exec())
