import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication,
    QGridLayout,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from calculator_logic import evaluate_expression


class CalculatorWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt6 Számológép")
        self.setFixedSize(340, 480)
        self.just_calculated = False

        self._setup_ui()
        self._apply_styles()

    def _setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()
        main_layout.setSpacing(12)
        main_layout.setContentsMargins(16, 16, 16, 16)
        central_widget.setLayout(main_layout)

        # Kijelző
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setFixedHeight(70)
        self.display.setPlaceholderText("0")
        main_layout.addWidget(self.display)

        grid_layout = QGridLayout()
        grid_layout.setSpacing(10)

        buttons = [
            ("C", 0, 0, "clear"), ("⌫", 0, 1, "action"), ("(", 0, 2, "action"), (")", 0, 3, "action"),
            ("7", 1, 0, "digit"), ("8", 1, 1, "digit"), ("9", 1, 2, "digit"), ("÷", 1, 3, "operator"),
            ("4", 2, 0, "digit"), ("5", 2, 1, "digit"), ("6", 2, 2, "digit"), ("×", 2, 3, "operator"),
            ("1", 3, 0, "digit"), ("2", 3, 1, "digit"), ("3", 3, 2, "digit"), ("-", 3, 3, "operator"),
            ("0", 4, 0, "digit"), (".", 4, 1, "digit"), ("=", 4, 2, "equals"), ("+", 4, 3, "operator"),
        ]

        for text, row, col, role in buttons:
            btn = QPushButton(text)
            btn.setFixedHeight(60)
            btn.setProperty("role", role)
            btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            btn.clicked.connect(lambda checked, t=text: self._on_button_click(t))
            grid_layout.addWidget(btn, row, col)

        main_layout.addLayout(grid_layout)

    def _apply_styles(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e2e;
            }
            QLineEdit {
                background-color: #181825;
                color: #cdd6f4;
                border: 2px solid #313244;
                border-radius: 10px;
                padding: 10px;
                font-size: 26px;
                font-weight: bold;
            }
            QPushButton {
                border: none;
                border-radius: 10px;
                font-size: 20px;
                font-weight: bold;
                color: #cdd6f4;
                background-color: #313244;
            }
            QPushButton:hover {
                background-color: #45475a;
            }
            QPushButton:pressed {
                background-color: #585b70;
            }
            QPushButton[role="operator"] {
                background-color: #f38ba8;
                color: #11111b;
            }
            QPushButton[role="operator"]:hover {
                background-color: #eba0ac;
            }
            QPushButton[role="equals"] {
                background-color: #a6e3a1;
                color: #11111b;
            }
            QPushButton[role="equals"]:hover {
                background-color: #94e2d5;
            }
            QPushButton[role="clear"] {
                background-color: #fab387;
                color: #11111b;
            }
            QPushButton[role="action"] {
                background-color: #45475a;
            }
        """)

    def _on_button_click(self, text: str):
        current_text = self.display.text()

        
        if current_text in ("Nullával nem osztható", "Hibás kifejezés"):
            current_text = ""

        if text == "C":
            self.display.clear()
            self.just_calculated = False
        elif text == "⌫":
            self.display.setText(current_text[:-1])
            self.just_calculated = False
        elif text == "=":
            result = evaluate_expression(current_text)
            self.display.setText(result)
            self.just_calculated = True
        else:
            if self.just_calculated and text not in ("+", "-", "×", "÷"):
                current_text = ""
            self.just_calculated = False
            self.display.setText(current_text + text)

    def keyPressEvent(self, event):
        key = event.key()
        char = event.text()

        if key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self._on_button_click("=")
        elif key == Qt.Key.Key_Backspace:
            self._on_button_click("⌫")
        elif key == Qt.Key.Key_Escape:
            self._on_button_click("C")
        elif char in "0123456789.()+-":
            self._on_button_click(char)
        elif char == "*":
            self._on_button_click("×")
        elif char == "/":
            self._on_button_click("÷")


def main():
    app = QApplication(sys.argv)
    window = CalculatorWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()