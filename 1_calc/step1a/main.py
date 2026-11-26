import sys
from PySide6 import QtWidgets
 
from design import Ui_MainWindow as Design    # Это наш конвертированный файл дизайна

class ExampleApp(QtWidgets.QMainWindow, Design):
    # Основное поведение класса наследуется из Qt, а виджеты - из design.py
    def __init__(self):
        super().__init__()
        self.setupUi(self)  # Этот метод из design.py, он инициализирует виджеты
 
if __name__ == '__main__':  # Если мы запускаем файл напрямую, а не импортируем
    app = QtWidgets.QApplication(sys.argv)  # Новый экземпляр QApplication
    window = ExampleApp()  # Создаём объект класса ExampleApp
    window.show()  # Показываем окно
    app.exec()  # и запускаем приложение
