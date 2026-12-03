import sys
import datetime
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox, QGridLayout)


app = QApplication(sys.argv)
root = QWidget()
grid = QGridLayout()
today = datetime.date.today().replace(day=1).weekday()
todayMonth = datetime.date.today().month
todayYear = datetime.date.today().year
monthDict = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}

startMonth = [monthDict.get(todayMonth - 1) for _ in range(0, today)]
midMonth = [i for i in range(1, monthDict.get(todayMonth) + 1)]
endMonth = [i for i in range(1, 43 -  len(startMonth) - len(midMonth))]

buttonList =startMonth + midMonth + endMonth
print(buttonList)

for i in range(0, len(buttonList)):
    dateButton = QPushButton(str(buttonList[i]))
    grid.addWidget(dateButton, i // 7, i % 7)

    
root.setLayout(grid)
root.show()

sys.exit(app.exec())