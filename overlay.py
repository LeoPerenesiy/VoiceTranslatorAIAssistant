from PyQt6.QtWidgets import QWidget, QLabel, QScrollArea, QVBoxLayout
from PyQt6.QtCore import Qt


class Overlay(QWidget):
    def __init__(self):
        super().__init__()

        # 🟢 большое окно
        self.setGeometry(300, 200, 1000, 400)

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )

        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        # 🟢 контейнер
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        # 🟢 scroll area
        self.scroll = QScrollArea(self)
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("background: transparent; border: none;")

        # 🟢 label (текст)
        self.label = QLabel("Hello 👋")
        self.label.setWordWrap(True)
        self.label.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)

        self.label.setStyleSheet("""
            color: white;
            font-size: 28px;
            background-color: rgba(0, 0, 0, 140);
            padding: 20px;
            border-radius: 16px;
        """)

        self.scroll.setWidget(self.label)

        layout.addWidget(self.scroll)

        self.setLayout(layout)

    # 🧠 обновление текста
    def update_text(self, text):
        self.label.setText(self.label.text() + "\n\n" + text)

        # 🔥 авто прокрутка вниз
        self.scroll.verticalScrollBar().setValue(
            self.scroll.verticalScrollBar().maximum()
        )