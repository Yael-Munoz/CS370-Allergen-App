from PySide6.QtWidgets import (
    QMainWindow, QWidget, QLabel, QVBoxLayout,
    QPushButton, QLineEdit, QTextEdit, QCheckBox, QStackedWidget,
    QGridLayout, QGroupBox, QMessageBox
)
from PySide6.QtCore import Qt
from backend.db_manager import DatabaseManager
from backend.allergen_scanner import scan_ingredients

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("SafeSnacks")
        self.setMinimumSize(800, 600)

        # Initialize Database Manager & Active User tracker
        self.db = DatabaseManager()
        self.current_user = None

        self.is_login_mode = True

        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)

        self.stacked_widget.addWidget(self.build_auth_screen())    # Index 0
        self.stacked_widget.addWidget(self.build_profile_screen()) # Index 1
        self.stacked_widget.addWidget(self.build_recipe_screen())  # Index 2

    def build_auth_screen(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setAlignment(Qt.AlignCenter)

        title = QLabel("SafeSnacks")
        title.setStyleSheet("font-size: 32px; font-weight: bold; color: #2E7D32;")
        layout.addWidget(title, alignment=Qt.AlignCenter)

        self.auth_header = QLabel("Log In to Your Account")
        self.auth_header.setStyleSheet("font-size: 16px; color: #555555; margin-bottom: 10px;")
        layout.addWidget(self.auth_header, alignment=Qt.AlignCenter)

        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText("Username")
        self.user_input.setFixedWidth(260)

        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Password")
        self.pass_input.setEchoMode(QLineEdit.Password)
        self.pass_input.setFixedWidth(260)

        self.submit_btn = QPushButton("Log In")
        self.submit_btn.setFixedWidth(260)
        self.submit_btn.setStyleSheet("background-color: #2E7D32; color: white; padding: 8px; font-weight: bold;")
        self.submit_btn.clicked.connect(self.handle_auth_submit)

        self.toggle_mode_btn = QPushButton("Don't have an account? Create one")
        self.toggle_mode_btn.setFlat(True)
        self.toggle_mode_btn.setFixedWidth(260)
        self.toggle_mode_btn.clicked.connect(self.toggle_auth_mode)

        layout.addWidget(self.user_input)
        layout.addWidget(self.pass_input)
        layout.addWidget(self.submit_btn)
        layout.addWidget(self.toggle_mode_btn)
        return widget

    def build_profile_screen(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)

        title = QLabel("Select Your Allergies")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        layout.addWidget(title)

        group = QGroupBox("Allergens")
        grid = QGridLayout(group)
        allergens = ["Peanuts", "Tree Nuts", "Dairy", "Eggs", "Gluten", "Soy", "Fish", "Shellfish"]

        self.allergen_boxes = {}
        for i, name in enumerate(allergens):
            cb = QCheckBox(name)
            self.allergen_boxes[name] = cb
            grid.addWidget(cb, i // 2, i % 2)

        layout.addWidget(group)

        continue_btn = QPushButton("Save & Open Scanner")
        continue_btn.setStyleSheet("background-color: #2E7D32; color: white; padding: 10px; font-weight: bold;")
        continue_btn.clicked.connect(self.save_and_go_to_recipe)
        layout.addWidget(continue_btn)

        return widget

    def build_recipe_screen(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)

        title = QLabel("Recipe & Ingredient Scanner")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        layout.addWidget(title)

        layout.addWidget(QLabel("Paste Ingredients Here:"))
        self.ingredient_input = QTextEdit()
        self.ingredient_input.setPlaceholderText("e.g. Flour, Peanut Butter, Milk, Sugar...")
        layout.addWidget(self.ingredient_input)

        scan_btn = QPushButton("Scan Ingredients")
        scan_btn.setStyleSheet("background-color: #2E7D32; color: white; padding: 10px;")
        scan_btn.clicked.connect(self.handle_scan)
        layout.addWidget(scan_btn)

        layout.addWidget(QLabel("Analysis Results:"))
        self.results_output = QTextEdit()
        self.results_output.setReadOnly(True)
        layout.addWidget(self.results_output)

        return widget

    def toggle_auth_mode(self):
        self.is_login_mode = not self.is_login_mode
        if self.is_login_mode:
            self.auth_header.setText("Log In to Your Account")
            self.submit_btn.setText("Log In")
            self.toggle_mode_btn.setText("Don't have an account? Create one")
        else:
            self.auth_header.setText("Create a New Account")
            self.submit_btn.setText("Create Account")
            self.toggle_mode_btn.setText("Already have an account? Log In")

    def handle_auth_submit(self):
        username = self.user_input.text().strip()
        password = self.pass_input.text().strip()

        if not username or not password:
            QMessageBox.warning(self, "Input Error", "Please enter both a username and password.")
            return

        if self.is_login_mode:
            success, msg, user_data = self.db.authenticate_user(username, password)
            if success:
                self.current_user = username
                # Check stored checkboxes for user
                saved_allergies = user_data.get("allergies", [])
                for name, cb in self.allergen_boxes.items():
                    cb.setChecked(name in saved_allergies)
                
                self.stacked_widget.setCurrentIndex(1)
            else:
                QMessageBox.warning(self, "Login Failed", msg)
        else:
            success, msg = self.db.create_user(username, password)
            if success:
                self.current_user = username
                QMessageBox.information(self, "Success", "Account created! Please select your allergies.")
                self.stacked_widget.setCurrentIndex(1)
            else:
                QMessageBox.warning(self, "Registration Failed", msg)

    def save_and_go_to_recipe(self):
        if self.current_user:
            selected = [name for name, cb in self.allergen_boxes.items() if cb.isChecked()]
            self.db.save_allergies(self.current_user, selected)
        self.stacked_widget.setCurrentIndex(2)

    def handle_scan(self):
        text = self.ingredient_input.toPlainText()
        if not text.strip():
            self.results_output.setText("Please enter ingredients to scan.")
            return

        active_allergens = [name for name, cb in self.allergen_boxes.items() if cb.isChecked()]
        if not active_allergens:
            self.results_output.setText("Select at least one allergy on the previous screen first.")
            return

        try:
            flagged = scan_ingredients(text, active_allergens)
        except Exception as e:
            self.results_output.setText(f"Scan failed: {e}")
            return

        if not flagged:
            self.results_output.setText("Safe: No selected allergens detected in the provided text.")
            return

        lines = []
        for item in flagged:
            lines.append(
                f"FLAG: '{item['ingredient']}' matches {item['matched_allergen']}\n"
                f"  Why: {item['explanation']}\n"
                f"  Alternative: {item['alternative']}\n"
            )
        self.results_output.setText("\n".join(lines))