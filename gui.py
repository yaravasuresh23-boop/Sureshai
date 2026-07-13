import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QTextEdit,
    QLineEdit,
    QPushButton
)

from memory import load_chat, save_chat
from agents.memory_agent import process_input
from agents.planner_agent import planner
from ai import ask_ai


class DesktopWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("SureshAI")
        self.setGeometry(100, 100, 800, 600)

        layout = QVBoxLayout()

        self.chat = QTextEdit()
        self.chat.setReadOnly(True)

        self.input_box = QLineEdit()
        self.input_box.returnPressed.connect(self.send_message)

        self.send_button = QPushButton("Send")
        self.send_button.clicked.connect(self.send_message)

        layout.addWidget(self.chat)
        layout.addWidget(self.input_box)
        layout.addWidget(self.send_button)

        self.setLayout(layout)

        # load previous chat
        self.chat_history = load_chat() or []

    def send_message(self):
        text = self.input_box.text().strip()

        if not text:
            return

        # show user message
        self.chat.append(f"You: {text}")

        # 1. memory agent
        response = process_input(text)

        # 2. planner agent
        if response is None:
            response = planner(text)

        # 3. AI fallback
        if response is None:
            response = ask_ai(text)

        if response is None:
            response = "Sorry, I couldn't process that."

        # show AI response
        self.chat.append(f"AI: {response}")

        # save chat memory
        self.chat_history.append({"role": "user", "content": text})
        self.chat_history.append({"role": "assistant", "content": response})

        save_chat(self.chat_history)

        # clear input
        self.input_box.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = DesktopWindow()
    window.show()

    sys.exit(app.exec_())