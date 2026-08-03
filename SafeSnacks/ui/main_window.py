from PySide6.QtWidgets import (
    QMainWindow, QWidget, QLabel, QVBoxLayout, QHBoxLayout,
    QPushButton, QLineEdit, QTextEdit, QCheckBox, QStackedWidget,
    QGridLayout, QGroupBox, QMessageBox, QListWidget, QListWidgetItem, QSplitter,
    QSpinBox, QComboBox
)
from PySide6.QtCore import Qt
from backend.db_manager import DatabaseManager
from backend.allergen_scanner import AllergenScanner
from backend.recipe_scaler import RecipeScaler
from backend.models import User, AllergyProfile
from backend.Recipe import Recipe

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("SafeSnacks")
        self.setMinimumSize(900, 650)

        self.db = DatabaseManager()
        self.scanner = AllergenScanner()
        self.scaler = RecipeScaler()
        self.current_user = None
        self.current_recipe = None
        self.history_records = []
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
        main_layout = QVBoxLayout(widget)

        header_layout = QHBoxLayout()

        self.user_label = QLabel("Logged in as: -")
        self.user_label.setStyleSheet("font-size: 14px; font-weight: bold; color: #2E7D32;")
        header_layout.addWidget(self.user_label)

        header_layout.addStretch()

        edit_allergies_btn = QPushButton("Edit Allergies")
        edit_allergies_btn.setStyleSheet("padding: 6px 12px; font-weight: bold;")
        edit_allergies_btn.clicked.connect(self.go_to_profile)
        header_layout.addWidget(edit_allergies_btn)

        logout_btn = QPushButton("Log Out")
        logout_btn.setStyleSheet("padding: 6px 12px;")
        logout_btn.clicked.connect(self.handle_logout)
        header_layout.addWidget(logout_btn)

        main_layout.addLayout(header_layout)

        title = QLabel("Recipe & Ingredient Scanner")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        main_layout.addWidget(title)

        splitter = QSplitter(Qt.Horizontal)

        history_widget = QWidget()
        history_layout = QVBoxLayout(history_widget)
        history_layout.setContentsMargins(0, 0, 10, 0)

        history_label = QLabel("Previous Scans:")
        history_label.setStyleSheet("font-size: 14px; font-weight: bold;")
        history_layout.addWidget(history_label)

        self.history_list = QListWidget()
        self.history_list.itemClicked.connect(self.on_history_item_clicked)
        history_layout.addWidget(self.history_list)

        splitter.addWidget(history_widget)

        scanner_widget = QWidget()
        scanner_layout = QVBoxLayout(scanner_widget)
        scanner_layout.setContentsMargins(10, 0, 0, 0)

        scanner_layout.addWidget(QLabel("Paste Ingredients or Dish Name Here:"))
        self.ingredient_input = QTextEdit()
        self.ingredient_input.setPlaceholderText("e.g. Pad Thai with peanuts, eggs, and shrimp...")
        scanner_layout.addWidget(self.ingredient_input)

        modify_group = QGroupBox("Modify Ingredients")
        modify_layout = QVBoxLayout(modify_group)

        load_ingredients_btn = QPushButton("Load Ingredients from Text")
        load_ingredients_btn.clicked.connect(self.handle_load_ingredients)
        modify_layout.addWidget(load_ingredients_btn)

        self.ingredient_list_widget = QListWidget()
        self.ingredient_list_widget.setSelectionMode(QListWidget.ExtendedSelection)
        modify_layout.addWidget(self.ingredient_list_widget)

        add_ingredient_row = QHBoxLayout()
        self.new_ingredient_input = QLineEdit()
        self.new_ingredient_input.setPlaceholderText("e.g. 2 cups almond milk")
        add_ingredient_row.addWidget(self.new_ingredient_input)

        add_ingredient_btn = QPushButton("Add Ingredient")
        add_ingredient_btn.clicked.connect(self.handle_add_ingredient)
        add_ingredient_row.addWidget(add_ingredient_btn)
        modify_layout.addLayout(add_ingredient_row)

        remove_ingredient_btn = QPushButton("Remove Selected")
        remove_ingredient_btn.clicked.connect(self.handle_remove_ingredient)
        modify_layout.addWidget(remove_ingredient_btn)

        scanner_layout.addWidget(modify_group)

        scan_btn = QPushButton("Scan Ingredients")
        scan_btn.setStyleSheet("background-color: #2E7D32; color: white; padding: 10px; font-weight: bold;")
        scan_btn.clicked.connect(self.handle_scan)
        scanner_layout.addWidget(scan_btn)

        scanner_layout.addWidget(QLabel("Analysis Results:"))
        self.results_output = QTextEdit()
        self.results_output.setReadOnly(True)
        scanner_layout.addWidget(self.results_output)

        scale_row = QHBoxLayout()
        scale_row.addWidget(QLabel("Original Servings:"))
        self.original_servings_input = QSpinBox()
        self.original_servings_input.setRange(1, 100)
        self.original_servings_input.setValue(4)
        scale_row.addWidget(self.original_servings_input)

        scale_row.addWidget(QLabel("Scale To:"))
        self.target_servings_input = QSpinBox()
        self.target_servings_input.setRange(1, 100)
        self.target_servings_input.setValue(4)
        scale_row.addWidget(self.target_servings_input)

        scale_btn = QPushButton("Scale Recipe")
        scale_btn.setStyleSheet("background-color: #2E7D32; color: white; padding: 10px; font-weight: bold;")
        scale_btn.clicked.connect(self.handle_scale)
        scale_row.addWidget(scale_btn)

        scanner_layout.addLayout(scale_row)

        scanner_layout.addWidget(QLabel("Scaled Recipe:"))
        self.scaled_output = QTextEdit()
        self.scaled_output.setReadOnly(True)
        scanner_layout.addWidget(self.scaled_output)

        convert_row = QHBoxLayout()
        convert_row.addWidget(QLabel("Convert To:"))
        self.unit_system_input = QComboBox()
        self.unit_system_input.addItems(["Metric", "US Customary"])
        convert_row.addWidget(self.unit_system_input)

        convert_btn = QPushButton("Convert Units")
        convert_btn.setStyleSheet("background-color: #2E7D32; color: white; padding: 10px; font-weight: bold;")
        convert_btn.clicked.connect(self.handle_convert)
        convert_row.addWidget(convert_btn)

        scanner_layout.addLayout(convert_row)

        scanner_layout.addWidget(QLabel("Converted Recipe:"))
        self.converted_output = QTextEdit()
        self.converted_output.setReadOnly(True)
        scanner_layout.addWidget(self.converted_output)

        splitter.addWidget(scanner_widget)
        splitter.setSizes([260, 640])

        main_layout.addWidget(splitter)
        return widget

    def go_to_profile(self):
        self.stacked_widget.setCurrentIndex(1)

    def handle_logout(self):
        self.current_user = None
        self.current_recipe = None
        self.user_input.clear()
        self.pass_input.clear()
        self.ingredient_input.clear()
        self.results_output.clear()
        self.scaled_output.clear()
        self.converted_output.clear()
        self.ingredient_list_widget.clear()
        self.new_ingredient_input.clear()
        self.history_list.clear()
        self.history_records = []
        for cb in self.allergen_boxes.values():
            cb.setChecked(False)
        self.stacked_widget.setCurrentIndex(0)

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
            success, msg, user = User.login(self.db, username, password)
            if success:
                self.current_user = user
                self.user_label.setText(f"Logged in as: {self.current_user.username}")
                saved_allergies = self.current_user.allergy_profile.get_active_allergens()
                for name, cb in self.allergen_boxes.items():
                    cb.setChecked(name in saved_allergies)

                self.load_history()
                self.stacked_widget.setCurrentIndex(1)
            else:
                QMessageBox.warning(self, "Login Failed", msg)
        else:
            success, msg, user = User.register(self.db, username, password)
            if success:
                self.current_user = user
                self.user_label.setText(f"Logged in as: {self.current_user.username}")
                QMessageBox.information(self, "Success", "Account created! Please select your allergies.")
                self.load_history()
                self.stacked_widget.setCurrentIndex(1)
            else:
                QMessageBox.warning(self, "Registration Failed", msg)

    def save_and_go_to_recipe(self):
        if self.current_user:
            selected = [name for name, cb in self.allergen_boxes.items() if cb.isChecked()]
            self.current_user.allergy_profile = AllergyProfile(selected)
            self.current_user.update_allergies(self.db)
        self.load_history()
        self.stacked_widget.setCurrentIndex(2)

    def handle_load_ingredients(self):
        text = self.ingredient_input.toPlainText()
        if not text.strip():
            QMessageBox.warning(self, "Input Error", "Please enter a recipe or ingredient list first.")
            return

        self.current_recipe = Recipe(
            text, self.original_servings_input.value(), self.target_servings_input.value()
        )
        self.refresh_ingredient_list()

    def refresh_ingredient_list(self):
        self.ingredient_list_widget.clear()
        if not self.current_recipe:
            return
        for ingredient in self.current_recipe.get_ingredients():
            self.ingredient_list_widget.addItem(ingredient)

    def handle_add_ingredient(self):
        new_ingredient = self.new_ingredient_input.text().strip()
        if not new_ingredient:
            return

        if not self.current_recipe:
            self.current_recipe = Recipe(
                self.ingredient_input.toPlainText(),
                self.original_servings_input.value(),
                self.target_servings_input.value(),
            )

        self.current_recipe.add_ingredient(new_ingredient)
        self.ingredient_input.setPlainText(self.current_recipe.get_ingredient_text())
        self.new_ingredient_input.clear()
        self.refresh_ingredient_list()

    def handle_remove_ingredient(self):
        if not self.current_recipe:
            return

        selected_items = self.ingredient_list_widget.selectedItems()
        if not selected_items:
            return

        for item in selected_items:
            self.current_recipe.remove_ingredient(item.text())

        self.ingredient_input.setPlainText(self.current_recipe.get_ingredient_text())
        self.refresh_ingredient_list()

    def load_history(self):
        if not self.current_user:
            return
        self.history_list.clear()
        self.history_records = self.db.get_user_history(self.current_user.username)

        for record in self.history_records:
            snippet = record.get_input_text().replace("\n", " ")
            if len(snippet) > 28:
                snippet = snippet[:25] + "..."
            time_str = record.get_timestamp()
            display_text = f"[{time_str}] {snippet}" if time_str else snippet

            item = QListWidgetItem(display_text)
            self.history_list.addItem(item)

    def on_history_item_clicked(self, item):
        row = self.history_list.row(item)
        if 0 <= row < len(self.history_records):
            record = self.history_records[row]
            self.ingredient_input.setText(record.get_input_text())
            self.display_scan_results(record.get_results())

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
            flagged = self.scanner.scan_ingredients(text, active_allergens)
        except Exception as e:
            self.results_output.setText(f"Scan failed: {e}")
            return

        self.display_scan_results(flagged)

        if self.current_user:
            self.db.save_scan(self.current_user.username, text, flagged)
            self.load_history()

    def handle_scale(self):
        text = self.ingredient_input.toPlainText()
        if not text.strip():
            self.scaled_output.setText("Please enter a recipe to scale.")
            return

        original_servings = self.original_servings_input.value()
        target_servings = self.target_servings_input.value()
        active_allergens = [name for name, cb in self.allergen_boxes.items() if cb.isChecked()]
        self.current_recipe = Recipe(text, original_servings, target_servings)

        try:
            scaled_lines = self.scaler.scale_recipe(text, original_servings, target_servings, active_allergens)
        except Exception as e:
            self.scaled_output.setText(f"Scaling failed: {e}")
            return

        if not scaled_lines:
            self.scaled_output.setText("Could not scale this recipe.")
            return

        self.scaled_output.setText("\n".join(scaled_lines))

    def handle_convert(self):
        text = self.ingredient_input.toPlainText()
        if not text.strip():
            self.converted_output.setText("Please enter a recipe to convert.")
            return

        target_system = self.unit_system_input.currentText()

        try:
            converted_lines = self.scaler.convert_measurements(text, target_system)
        except Exception as e:
            self.converted_output.setText(f"Conversion failed: {e}")
            return

        if not converted_lines:
            self.converted_output.setText("Could not convert this recipe.")
            return

        self.converted_output.setText("\n".join(converted_lines))

    def display_scan_results(self, flagged_items):
        if not flagged_items:
            self.results_output.setText("Safe: No selected allergens detected in the provided text.")
            return

        lines = []
        for item in flagged_items:
            lines.append(
                f"FLAG: '{item.get_ingredient()}' matches {item.get_matched_allergen()}\n"
                f"  Why: {item.get_explanation()}\n"
                f"  Alternative: {item.get_alternative()}\n"
            )
        self.results_output.setText("\n".join(lines))