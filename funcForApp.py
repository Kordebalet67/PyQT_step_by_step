import sys
import datetime #импорт
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QRadioButton, QTextEdit, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox, QGridLayout, QAbstractButton)
import pandas as pd
import os


class Functions:
    def saveTextAndWriteIntoListWidget(self, inputText: QTextEdit,
                                       dateButton: QAbstractButton,  
                                       listWidget: QListWidget):
        text = inputText.toPlainText()
        date = dateButton.text()
        print(text, date)
        df = pd.DataFrame({'Date' : [date], 'Text' : [text]})
        df.to_csv('dateText.csv', index=False, mode="a", sep=",", header=not os.path.isfile("dateText.csv"))

    


