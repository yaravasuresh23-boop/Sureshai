import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QTextEdit,
    QLineEdit,
    QPushButton,
    QHBoxLayout
)

from voice import listen, speak
from agents.planner_agent import planner
from ai import ask_ai


class SureshAIWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("SureshAI")
        self.resize(900, 600)

        layout = QVBoxLayout()

        # Chat area
        self.chat = QTextEdit()
        self.chat.setReadOnly(True)

        # Input box
        self.input = QLineEdit()
        self.input.setPlaceholderText("Type your message...")

        # Buttons
        button_layout = QHBoxLayout()

        self.voice_btn = QPushButton("🎤 Voice")
        self.send_btn = QPushButton("Send")
        self.clear_btn = QPushButton("Clear")

        button_layout.addWidget(self.voice_btn)
        button_layout.addWidget(self.send_btn)
        button_layout.addWidget(self.clear_btn)

        layout.addWidget(self.chat)
        layout.addWidget(self.input)
        layout.addLayout(button_layout)

        self.setLayout(layout)

        # Connect buttons
        self.send_btn.clicked.connect(self.send_message)
        self.voice_btn.clicked.connect(self.voice_message)
        self.clear_btn.clicked.connect(self.chat.clear)

    def get_response(self, text):
        """
        Send text to planner first.
        If planner doesn't handle it,
        send it to AI.
        """
        try:
            response = planner(text)

            if not response:
                response = ask_ai(text)

            return response

        except Exception as e:
            return f"Error: {e}"

    def send_message(self):

        text = self.input.text().strip()

        if not text:
            return

        self.chat.append(f"You: {text}")

        response = self.get_response(text)

        self.chat.append(f"AI: {response}")

        speak(response)

        self.input.clear()

    def voice_message(self):

        self.chat.append("🎤 Listening...")

        text = listen()

        if not text:
            self.chat.append("AI: I couldn't understand you.")
            return

        self.chat.append(f"You: {text}")

        response = self.get_response(text)

        self.chat.append(f"AI: {response}")

        speak(response)


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = SureshAIWindow()
    window.show()

    sys.exit(app.exec())