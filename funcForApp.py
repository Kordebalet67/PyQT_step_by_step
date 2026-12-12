import sys
import datetime #импорт
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QRadioButton, QTextEdit, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox, QGridLayout, QAbstractButton)
import pandas as pd
import os
import csv
import datetime


class Functions:
    def saveTextAndWriteIntoListWidget(self, inputText: QLineEdit,
                                       dateButton: QAbstractButton):
        text = inputText.text()
        date = dateButton.text()
        df = pd.DataFrame({'Date' : [date], 'Text' : [text]})
        df.to_csv('dateText.csv', index=False, mode="a", sep=",", header=not os.path.isfile("dateText.csv"))
        inputText.clear()

    def getInformationFromCsv(self, date: QAbstractButton, 
                              listWidget: QListWidget):
        try:
            listWidget.clear()
            df = pd.read_csv('dateText.csv', index_col='Date')
            dateText = df.loc[int(date.text())]
            allText = dateText['Text']
            if type(allText) == str:
                listWidget.addItem(allText)
            else:
                for item in allText:
                        listWidget.addItem(item)

        except Exception as e:
            print(e)
            listWidget.clear()

    def changeMonths(self, todayMonth: int, todayYear: int):
        listMonths = ['Декабрь', 'Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь']
        return listMonths[todayMonth] + ' ' + str(todayYear)



    


