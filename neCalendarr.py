import sys
import datetime #импорт
from PyQt6.QtCore import Qt
from functools import partial
from PyQt6.QtWidgets import (QApplication, QButtonGroup, QRadioButton, QTextEdit, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox, QGridLayout)
from funcForApp import Functions

func = Functions()
app = QApplication(sys.argv)
root = QWidget()
grid = QGridLayout()
listWidget = QListWidget()
lineEdit = QTextEdit()
pushButton = QPushButton()


today = datetime.date.today().replace(day=1).weekday()
todayMonth = datetime.date.today().month
todayYear = datetime.date.today().year
monthDict = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}

startMonth = [monthDict.get(todayMonth - 1) for _ in range(0, today)]
midMonth = [i for i in range(1, monthDict.get(todayMonth) + 1)]
endMonth = [i for i in range(1, 43 -  len(startMonth) - len(midMonth))]

buttonList = startMonth + midMonth + endMonth

labelList = ['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ', 'СБ', 'ВС']
buttonGroup = QButtonGroup(root)

for k in range(0, len(labelList)):
    labelDate = QLabel()
    labelDate.setText(labelList[k])
    grid.addWidget(labelDate, 0, k)

listButtons = []

for i in range(0, len(buttonList)):
    dateButton = QPushButton(str(buttonList[i]))
    dateButton.setCheckable(True)
    def check(dateButton):
        return dateButton
    buttonGroup.addButton(dateButton)
    grid.addWidget(dateButton, i // 7 + 1, i % 7)

pushButton.setText('Добавить задачу')
pushButton.clicked.connect(lambda: func.saveTextAndWriteIntoListWidget(lineEdit, buttonGroup.checkedButton(), listWidget))

grid.addWidget(listWidget, 7, 0, 2, 7)
grid.addWidget(lineEdit, 10, 0, 1, 5)
grid.addWidget(pushButton, 10, 5, 1, 2)
root.resize(400, 400)
root.setLayout(grid)

root.show()

sys.exit(app.exec())