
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
    QHeaderView
)
from PyQt6.QtCore import Qt


app = QApplication(sys.argv)
window = QWidget()

window.setWindowTitle("Учёт покупок")
window.resize(800, 600)

purchases = []

# Заголовок
title = QLabel("Мои покупки")
title.setAlignment(Qt.AlignmentFlag.AlignHCenter)

# Поля ввода
name_input = QLineEdit()
name_input.setPlaceholderText("Название покупки")

price_input = QDoubleSpinBox()
price_input.setRange(0, 1000000)
price_input.setDecimals(2)
price_input.setSuffix(" руб.")

# Горизонтальное расположение полей
input_layout = QHBoxLayout()
input_layout.addWidget(name_input)
input_layout.addWidget(price_input)

# Кнопка
add_button = QPushButton("Добавить покупку")

# Надпись над таблицей
describe = QLabel("Затраты")

# Таблица
table = QTableWidget()
table.setColumnCount(2)
table.setHorizontalHeaderLabels([
    "Название",
    "Стоимость"
])

table.horizontalHeader().setSectionResizeMode(
    QHeaderView.ResizeMode.Stretch
)

# Главный компоновщик
layout = QVBoxLayout()

layout.addWidget(title)
layout.addLayout(input_layout)
layout.addWidget(add_button)
layout.addWidget(describe)
layout.addWidget(table)

window.setLayout(layout)


def add_purchase():
    name = name_input.text().strip()
    price = price_input.value()

    if name == "":
        print("Название покупки не указано")
        return

    if price <= 0:
        print("Стоимость должна быть больше нуля")
        return

    purchase = {
        "name": name,
        "price": price
    }

    purchases.append(purchase)

    update_table()

    name_input.clear()
    price_input.setValue(0)


def update_table():
    table.setRowCount(len(purchases))

    for row, purchase in enumerate(purchases):
        name = purchase["name"]
        price = purchase["price"]

        table.setItem(
            row,
            0,
            QTableWidgetItem(name)
        )

        table.setItem(
            row,
            1,
            QTableWidgetItem(f"{price:.2f} руб.")
        )


add_button.clicked.connect(add_purchase)

window.show()
sys.exit(app.exec())
