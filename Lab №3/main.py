import sqlite3
import sys

from PyQt5.QtGui import QStandardItem, QStandardItemModel
from PyQt5.QtWidgets import (
    QAction,
    QApplication,
    QComboBox,
    QFileDialog,
    QHBoxLayout,
    QDialog,
    QDialogButtonBox,
    QPlainTextEdit,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTabWidget,
    QTableView,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.connection = None
        self.table_views = []

        self.setWindowTitle("Работа с SQLite")
        self.resize(1000, 650)

        self.connect_button = QPushButton("Set connection")
        self.close_button = QPushButton("Close connection")
        self.bt1 = QPushButton("SELECT Column")
        self.bt2 = QPushButton("Query2")
        self.bt3 = QPushButton("Query3")
        self.sql_button = QPushButton("SQL query")
        self.columns_combo = QComboBox()
        self.columns_combo.addItem("Columns")
        self.connection_label = QLabel("Нет подключения к базе данных")

        self.close_button.setEnabled(False)
        self.sql_button.setEnabled(False)

        self.connect_button.clicked.connect(self.set_connection)
        self.close_button.clicked.connect(self.close_connection)
        self.bt1.clicked.connect(self.select_names)
        self.bt2.clicked.connect(self.query2)
        self.bt3.clicked.connect(self.query3)
        self.sql_button.clicked.connect(self.custom_query)
        self.columns_combo.currentTextChanged.connect(self.select_column)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.connect_button)
        buttons_layout.addWidget(self.close_button)
        buttons_layout.addWidget(self.bt1)
        buttons_layout.addWidget(self.columns_combo)
        buttons_layout.addWidget(self.bt2)
        buttons_layout.addWidget(self.bt3)
        buttons_layout.addWidget(self.sql_button)

        self.tabs = QTabWidget()

        for number in range(1, 6):
            table = QTableView()
            table.setSelectionBehavior(QTableView.SelectRows)
            table.setEditTriggers(QTableView.NoEditTriggers)
            table.setAlternatingRowColors(True)
            table.horizontalHeader().setStretchLastSection(True)
            self.table_views.append(table)
            self.tabs.addTab(table, "Tab" + str(number))

        main_layout = QVBoxLayout()
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.connection_label)
        main_layout.addWidget(self.tabs)

        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

        menu = self.menuBar().addMenu("Menu")
        self.set_connection_action = QAction("Set connection", self)
        self.close_connection_action = QAction("Close connection", self)
        self.sql_action = QAction("Execute SQL query", self)

        self.close_connection_action.setEnabled(False)
        self.sql_action.setEnabled(False)

        self.set_connection_action.triggered.connect(self.set_connection)
        self.close_connection_action.triggered.connect(self.close_connection)
        self.sql_action.triggered.connect(self.custom_query)

        menu.addAction(self.set_connection_action)
        menu.addAction(self.close_connection_action)
        menu.addSeparator()
        menu.addAction(self.sql_action)

    def set_connection(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите базу данных",
            "",
            "Базы данных SQLite (*.db *.sqlite *.sqlite3);;Все файлы (*)",
        )

        if not file_name:
            return

        if self.connection is not None:
            self.connection.close()

        self.connection = sqlite3.connect(file_name)
        columns = self.run_query("SELECT * FROM sqlite_master", 0)

        self.columns_combo.blockSignals(True)
        self.columns_combo.clear()
        self.columns_combo.addItems(columns)
        self.columns_combo.blockSignals(False)

        self.close_button.setEnabled(True)
        self.sql_button.setEnabled(True)
        self.close_connection_action.setEnabled(True)
        self.sql_action.setEnabled(True)
        self.connection_label.setText("Подключено: " + file_name)
        self.statusBar().showMessage("Соединение с базой данных установлено", 4000)
        self.tabs.setCurrentIndex(0)

    def close_connection(self):
        if self.connection is not None:
            self.connection.close()
            self.connection = None

        self.columns_combo.blockSignals(True)
        self.columns_combo.clear()
        self.columns_combo.addItem("Columns")
        self.columns_combo.blockSignals(False)

        for number in range(5):
            self.clear_table(number)

        self.close_button.setEnabled(False)
        self.sql_button.setEnabled(False)
        self.close_connection_action.setEnabled(False)
        self.sql_action.setEnabled(False)
        self.connection_label.setText("Нет подключения к базе данных")
        self.setWindowTitle("Работа с SQLite")
        self.statusBar().showMessage("Соединение закрыто", 3000)

    def check_connection(self):
        if self.connection is None:
            QMessageBox.information(self, "Нет подключения", "Сначала нажмите Set connection и выберите файл базы данных.")
            return False
        return True

    def clear_table(self, tab_number):
        table = self.table_views[tab_number]
        old_model = table.model()
        model = QStandardItemModel(table)
        table.setModel(model)

        if old_model is not None:
            old_model.deleteLater()

    def run_query(self, query, tab_number):
        cursor = self.connection.cursor()
        cursor.execute(query)

        if cursor.description is None:
            self.clear_table(tab_number)
            self.connection.commit()
            return []

        columns = [item[0] for item in cursor.description]
        rows = cursor.fetchall()

        table = self.table_views[tab_number]
        old_model = table.model()
        model = QStandardItemModel(table)
        model.setHorizontalHeaderLabels(columns)

        for row in rows:
            items = []
            for value in row:
                if value is None:
                    value = ""
                items.append(QStandardItem(str(value)))
            model.appendRow(items)

        table.setModel(model)
        table.resizeColumnsToContents()

        if old_model is not None:
            old_model.deleteLater()

        return columns

    def select_names(self):
        if not self.check_connection():
            return
        self.run_query("SELECT name FROM sqlite_master", 1)
        self.tabs.setCurrentIndex(1)

    def select_column(self, column):
        if self.connection is not None and column and column != "Columns":
            query = 'SELECT "' + column.replace('"', '""') + '" FROM sqlite_master'
            self.run_query(query, 2)
            self.tabs.setCurrentIndex(2)

    def query2(self):
        if not self.check_connection():
            return
        query = "SELECT name, type, tbl_name, sql FROM sqlite_master WHERE type = 'table' ORDER BY name"
        self.run_query(query, 3)
        self.tabs.setCurrentIndex(3)

    def query3(self):
        if not self.check_connection():
            return

        cursor = self.connection.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type = 'table' AND name NOT LIKE 'sqlite_%' "
            "ORDER BY name LIMIT 1"
        )
        result = cursor.fetchone()

        if result is not None:
            table_name = result[0].replace('"', '""')
            query = 'SELECT * FROM "' + table_name + '"'
            self.run_query(query, 4)
        else:
            self.clear_table(4)

        self.tabs.setCurrentIndex(4)

    def custom_query(self):
        if not self.check_connection():
            return

        dialog = QDialog(self)
        dialog.setWindowTitle("Выполнение SQL-запроса")
        dialog.resize(600, 350)

        layout = QVBoxLayout(dialog)
        layout.addWidget(QLabel("Введите SQL-запрос:"))

        query_input = QPlainTextEdit()
        query_input.setPlainText("SELECT * FROM sqlite_master")
        layout.addWidget(query_input)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.button(QDialogButtonBox.Ok).setText("Выполнить")
        buttons.button(QDialogButtonBox.Cancel).setText("Отмена")
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        layout.addWidget(buttons)

        if dialog.exec_() == QDialog.Accepted:
            query = query_input.toPlainText().strip()
            if query:
                try:
                    self.run_query(query, self.tabs.currentIndex())
                except sqlite3.Error as error:
                    QMessageBox.critical(self, "Ошибка SQL-запроса", str(error))


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
