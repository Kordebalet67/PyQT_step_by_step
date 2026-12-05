import sys
import datetime #импорт
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QRadioButton, QTextEdit, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox, QGridLayout)


class Functions:
    def saveTextAndWriteIntoListWidget(self, inputText: QTextEdit,  
                                       listWidget: QListWidget):
        text = inputText.toPlainText()
        
        # listWidget.addItem(text)


