
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QVBoxLayout,
    QPushButton
)
from PySide6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("SafeSnacks")
        self.setMinimumSize(900, 600)

        self.setup_ui()

    def setup_ui(self):
        # Main container
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layout
        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        # Temporary title
        title = QLabel("Welcome to SafeSnacks")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size: 32px;
            font-weight: bold;
            color: #2E7D32;
        """)

        layout.addWidget(title)

        # Create Account button
        create_account_button = QPushButton("Create Account")
        create_account_button.setStyleSheet("""
            QPushButton {
                font-size: 18px;
                padding: 12px;
                background-color: #2E7D32;
                color: white;
                border-radius: 8px;
            }

            QPushButton:hover {
                background-color: #1B5E20;
            }
        """)

        layout.addWidget(create_account_button)

        # Login button
        login_button = QPushButton("Login")
        login_button.setStyleSheet("""
            QPushButton {
                font-size: 18px;
                padding: 12px;
                background-color: #2E7D32;
                color: white;
                border-radius: 8px;
            }

            QPushButton:hover {
                background-color: #1B5E20;
            }
        """)

        layout.addWidget(login_button)

