import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QDoubleSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
    QHeaderView,
    QAbstractItemView
)
from PyQt6.QtCore import Qt

app = QApplication(sys.argv)
window = QWidget()

window.setWindowTitle("Учёт покупок")
window.resize(800, 600)

window.show()

title = QLabel("Мои покупки")
describe = QLabel("Затраты")

add_button = QPushButton("Добавить покупку")

table = QTableWidget()
table.setColumnCount(2)
table.setHorizontalHeaderLabels([
    "Название",
    "Стоимость"
])

name_input = QLineEdit()
name_input.setPlaceholderText('Название покупки')

price_input = QDoubleSpinBox()
price_input.setRange(0, 1000000)
price_input.setDecimals(2)
price_input.setSuffix(" руб.")

input_layout = QHBoxLayout()
input_layout.addWidget(name_input)
input_layout.addWidget(price_input)

layout = QVBoxLayout()
layout.addWidget(title)

layout.addLayout(input_layout)
#layout.addWidget(name_input)
layout.addWidget(describe)
#layout.addWidget(price_input)

title.setAlignment(Qt.AlignmentFlag.AlignHCenter)
layout.setAlignment(Qt.AlignmentFlag.AlignTop)

window.setLayout(layout)

sys.exit(app.exec())
