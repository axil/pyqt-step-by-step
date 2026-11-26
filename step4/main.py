import sys
from datetime import datetime
from PySide6 import QtWidgets, QtCore
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QIODevice, Slot


class ExampleApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        file = QFile('design.ui')
        file.open(QIODevice.ReadOnly)
        self.ui = loader.load(file, self)
        file.close()
        self.setCentralWidget(self.ui.centralWidget())
        QtCore.QMetaObject.connectSlotsByName(self)

    @Slot()
    def on_pushButton_clicked(self):
        self.ui.lineEdit.setText(str(datetime.now()))


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = ExampleApp()
    window.show()
    sys.exit(app.exec())
