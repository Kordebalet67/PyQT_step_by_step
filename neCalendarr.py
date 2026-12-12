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
lineEdit = QLineEdit()
pushButton = QPushButton()
leftButton = QPushButton()
rightButton = QPushButton()
labelMonthAndYear = QLabel()

todayDay = datetime.date.today().day
todayMonth = datetime.date.today().month
todayYear = datetime.date.today().year
today = datetime.date(todayYear, todayMonth, todayDay).replace(day=1).weekday()



monthDict = {0: 31, 1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
listMonths = ['Декабрь', 'Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь']

def changeMonths(i:int):
    global todayMonth, todayYear
    todayMonth += i
    return f'{listMonths[todayMonth % 12]}, {todayYear}'

print(listMonths[todayMonth % 12])

startMonth = [i for i in range(monthDict.get((todayMonth - 1)) - today + 1, monthDict.get((todayMonth - 1)) + 1)]
midMonth = [i for i in range(1, monthDict.get(todayMonth) + 1)]
endMonth = [i for i in range(1, 43 -  len(startMonth) - len(midMonth))]

buttonList = startMonth + midMonth + endMonth

labelList = ['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ', 'СБ', 'ВС']
buttonGroup = QButtonGroup(root)

labelMonthAndYear.setText(changeMonths(0)[0])

leftButton.clicked.connect(lambda : labelMonthAndYear.setText(changeMonths(-1)[0]))
rightButton.clicked.connect(lambda : labelMonthAndYear.setText(changeMonths(1)[0]))

grid.addWidget(leftButton, 0, 0)
grid.addWidget(labelMonthAndYear, 0, 3)
grid.addWidget(rightButton, 0, 6)


for k in range(0, len(labelList)):
    labelDate = QLabel()
    labelDate.setText(labelList[k])
    grid.addWidget(labelDate, 1, k)

listButtons = []

for i in range(0, len(buttonList)):
    dateButton = QPushButton(str(buttonList[i]))
    dateButton.setCheckable(True)
    dateButton.clicked.connect(lambda: func.getInformationFromCsv(buttonGroup.checkedButton(), listWidget))
    def check(dateButton):
        return dateButton
    buttonGroup.addButton(dateButton)
    if i < today or i >= len(startMonth) + len(midMonth):
        dateButton.setEnabled(False)
    grid.addWidget(dateButton, i // 7 + 2, i % 7)

pushButton.setText('Добавить задачу')
pushButton.clicked.connect(lambda: func.saveTextAndWriteIntoListWidget(lineEdit, buttonGroup.checkedButton()))
pushButton.clicked.connect(lambda: func.getInformationFromCsv(buttonGroup.checkedButton(), listWidget))


grid.addWidget(listWidget, 8, 0, 3, 7)
grid.addWidget(lineEdit, 11, 0, 1, 5)
grid.addWidget(pushButton, 11, 5, 1, 2)
root.resize(400, 400)
root.setLayout(grid)

root.show()

sys.exit(app.exec())