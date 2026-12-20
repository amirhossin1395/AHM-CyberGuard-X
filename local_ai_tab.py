# Copyright © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — local-only defensive AI.
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QFileDialog, QPlainTextEdit, QMessageBox
)

from local_ai import LocalAI, find_llama_cli, load_config, save_config


class LocalAITab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ai = LocalAI(self)
        config = load_config()

        self.engine_path = QLineEdit(config.get("llama_cli") or find_llama_cli())
        self.model_path = QLineEdit(config.get("model_path", ""))
        self.engine_path.setPlaceholderText("مسیر llama-cli.exe")
        self.model_path.setPlaceholderText("مسیر مدل GGUF محلی")

        engine_button = QPushButton("انتخاب موتور")
        model_button = QPushButton("انتخاب مدل GGUF")
        engine_button.clicked.connect(self.choose_engine)
        model_button.clicked.connect(self.choose_model)

        engine_row = QHBoxLayout()
        engine_row.addWidget(self.engine_path, 1)
        engine_row.addWidget(engine_button)
        model_row = QHBoxLayout()
        model_row.addWidget(self.model_path, 1)
        model_row.addWidget(model_button)

        self.question = QPlainTextEdit()
        self.question.setPlaceholderText(
            "سؤال امنیتی دفاعی‌ات را بنویس یا متن گزارش Nmap / TShark را برای تحلیل وارد کن..."
        )
        self.question.setMaximumHeight(125)
        self.answer = QPlainTextEdit()
        self.answer.setReadOnly(True)
        self.ask_button = QPushButton("پرسش از AHM Cyber AI")
        self.stop_button = QPushButton("توقف")
        self.stop_button.setEnabled(False)
        self.ask_button.clicked.connect(self.ask)
        self.stop_button.clicked.connect(self.stop)
        self.ai.output_ready.connect(self.append_output)
        self.ai.finished.connect(self.on_finished)

        buttons = QHBoxLayout()
        buttons.addWidget(self.ask_button)
        buttons.addWidget(self.stop_button)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("دستیار هوش مصنوعی آفلاین، با موتور llama.cpp و مدل GGUF محلی"))
        layout.addWidget(QLabel("موتور llama.cpp:"))
        layout.addLayout(engine_row)
        layout.addWidget(QLabel("مدل زبانی محلی:"))
        layout.addLayout(model_row)
        layout.addWidget(QLabel("پرسش یا متن گزارش:"))
        layout.addWidget(self.question)
        layout.addLayout(buttons)
        layout.addWidget(QLabel("پاسخ هوش مصنوعی:"))
        layout.addWidget(self.answer, 1)
        layout.addWidget(QLabel(
            "حریم خصوصی: این ماژول از API یا سرویس ابری استفاده نمی‌کند. "
            "مدل باید از قبل روی دستگاه موجود باشد. پاسخ‌ها اجرا یا به‌عنوان نتیجه اسکن تلقی نمی‌شوند."
        ))

    def choose_engine(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "انتخاب موتور llama.cpp", "", "Executable (llama-cli.exe);;All files (*)"
        )
        if path:
            self.engine_path.setText(path)
            self.persist()

    def choose_model(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "انتخاب مدل محلی", "", "مدل GGUF (*.gguf);;همه فایل‌ها (*)"
        )
        if path:
            self.model_path.setText(path)
            self.persist()

    def persist(self):
        save_config({
            "llama_cli": self.engine_path.text().strip(),
            "model_path": self.model_path.text().strip(),
        })

    def ask(self):
        engine = self.engine_path.text().strip()
        model = self.model_path.text().strip()
        question = self.question.toPlainText().strip()
        if not engine or not model or not question:
            QMessageBox.information(
                self, "اطلاعات ناقص",
                "مسیر موتور llama.cpp، فایل مدل GGUF و متن پرسش را وارد کنید."
            )
            return
        self.persist()
        self.answer.clear()
        self.answer.setPlainText("در حال اجرای مدل محلی...\n")
        try:
            self.ai.start(engine, model, question)
        except (OSError, RuntimeError, ValueError) as exc:
            QMessageBox.critical(self, "اجرای هوش مصنوعی ناموفق بود", str(exc))
            self.answer.setPlainText(str(exc))
            return
        self.ask_button.setEnabled(False)
        self.stop_button.setEnabled(True)

    def append_output(self, chunk):
        cursor = self.answer.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        self.answer.setTextCursor(cursor)
        self.answer.insertPlainText(chunk)

    def on_finished(self, _code, status):
        self.ask_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.answer.appendPlainText(f"\n\n[پایان پردازش: {status}]")

    def stop(self):
        self.ai.stop()
        self.ask_button.setEnabled(True)
        self.stop_button.setEnabled(False)
