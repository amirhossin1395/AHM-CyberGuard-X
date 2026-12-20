# Copyright © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — local defensive security analysis.
from pathlib import Path

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QFileDialog, QPlainTextEdit, QMessageBox, QProgressBar
)

from local_ai import LocalAI, find_llama_cli, load_config, save_config
from model_downloader import ModelDownloadWorker


class LocalAITab(QWidget):
    MODEL_URL = (
        "https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/"
        "resolve/main/qwen2.5-1.5b-instruct-q4_k_m.gguf"
    )
    MODEL_SHA256 = "eca68f83004d8b86fa1742ee507ddee8f4b2abce"

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ai = LocalAI(self)
        self.download_worker = None
        config = load_config()

        self.engine_path = QLineEdit(config.get("llama_cli") or find_llama_cli())
        self.model_path = QLineEdit(config.get("model_path", ""))
        self.engine_path.setPlaceholderText("مسیر llama-cli.exe")
        self.model_path.setPlaceholderText("مسیر مدل GGUF محلی")

        engine_button = QPushButton("انتخاب موتور")
        model_button = QPushButton("انتخاب مدل موجود")
        self.download_button = QPushButton("دانلود اختیاری مدل پیشنهادی (حدود ۱٫۱۲ گیگابایت)")
        engine_button.clicked.connect(self.choose_engine)
        model_button.clicked.connect(self.choose_model)
        self.download_button.clicked.connect(self.download_model)

        engine_row = QHBoxLayout()
        engine_row.addWidget(self.engine_path, 1)
        engine_row.addWidget(engine_button)
        model_row = QHBoxLayout()
        model_row.addWidget(self.model_path, 1)
        model_row.addWidget(model_button)

        self.report_input = QPlainTextEdit()
        self.report_input.setPlaceholderText(
            "متن گزارش اسکن مجاز، خروجی ابزار امنیتی یا تنظیمات سیستم آزمایشگاهی را اینجا وارد کن..."
        )
        self.report_input.setMaximumHeight(150)
        self.answer = QPlainTextEdit()
        self.answer.setReadOnly(True)
        self.analyze_button = QPushButton("تحلیل امنیتی گزارش")
        self.stop_button = QPushButton("توقف تحلیل")
        self.stop_button.setEnabled(False)
        self.analyze_button.clicked.connect(self.analyze)
        self.stop_button.clicked.connect(self.stop)
        self.ai.output_ready.connect(self.append_output)
        self.ai.finished.connect(self.on_finished)

        self.download_progress = QProgressBar()
        self.download_progress.setRange(0, 100)
        self.download_progress.setValue(0)
        self.download_progress.setVisible(False)
        self.cancel_download_button = QPushButton("لغو دانلود")
        self.cancel_download_button.setVisible(False)
        self.cancel_download_button.clicked.connect(self.cancel_download)

        buttons = QHBoxLayout()
        buttons.addWidget(self.analyze_button)
        buttons.addWidget(self.stop_button)
        download_row = QHBoxLayout()
        download_row.addWidget(self.download_button)
        download_row.addWidget(self.cancel_download_button)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("موتور تحلیل امنیتی آفلاین | llama.cpp + GGUF"))
        layout.addWidget(QLabel("موتور llama.cpp:"))
        layout.addLayout(engine_row)
        layout.addWidget(QLabel("مدل محلی:"))
        layout.addLayout(model_row)
        layout.addLayout(download_row)
        layout.addWidget(self.download_progress)
        layout.addWidget(QLabel("گزارش یا داده امنیتی برای تحلیل:"))
        layout.addWidget(self.report_input)
        layout.addLayout(buttons)
        layout.addWidget(QLabel("گزارش تحلیل و پیشنهادهای اصلاحی:"))
        layout.addWidget(self.answer, 1)
        layout.addWidget(QLabel(
            "این بخش چت عمومی نیست؛ فقط داده‌ای را که وارد می‌کنی تحلیل می‌کند. "
            "از مدل برای سیستم‌ها و آزمایشگاه‌های دارای مجوز استفاده کن. "
            "مدل فقط پیشنهاد می‌دهد و خودش اسکن یا فرمان اجرا نمی‌کند. "
            "دانلود مدل اختیاری است و فقط با فشردن دکمه آغاز می‌شود."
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

    def download_model(self):
        if self.download_worker and self.download_worker.isRunning():
            return
        target, _ = QFileDialog.getSaveFileName(
            self, "ذخیره مدل GGUF", "qwen2.5-1.5b-instruct-q4_k_m.gguf",
            "مدل GGUF (*.gguf)"
        )
        if not target:
            return
        if not target.lower().endswith(".gguf"):
            target += ".gguf"
        if Path(target).exists():
            answer = QMessageBox.question(
                self, "جایگزینی فایل",
                "این فایل از قبل وجود دارد. جایگزین شود؟"
            )
            if answer != QMessageBox.Yes:
                return

        self.download_worker = ModelDownloadWorker(
            self.MODEL_URL, target, self.MODEL_SIZE, self
        )
        self.download_worker.progress.connect(self.download_progress.setValue)
        self.download_worker.status.connect(self.answer.setPlainText)
        self.download_worker.completed.connect(self.download_completed)
        self.download_progress.setValue(0)
        self.download_progress.setVisible(True)
        self.cancel_download_button.setVisible(True)
        self.download_button.setEnabled(False)
        self.download_worker.start()

    def cancel_download(self):
        if self.download_worker:
            self.download_worker.cancel()
            self.cancel_download_button.setEnabled(False)

    def download_completed(self, success, message, path):
        self.download_button.setEnabled(True)
        self.cancel_download_button.setEnabled(True)
        self.cancel_download_button.setVisible(False)
        self.download_progress.setVisible(False)
        self.answer.setPlainText(message)
        if success:
            self.model_path.setText(path)
            self.persist()
            QMessageBox.information(self, "دانلود کامل شد", "مدل دریافت شد و اندازه و ساختار GGUF بررسی شدند.")

    def analyze(self):
        engine = self.engine_path.text().strip()
        model = self.model_path.text().strip()
        report = self.report_input.toPlainText().strip()
        if not engine or not model or not report:
            QMessageBox.information(
                self, "اطلاعات ناقص",
                "موتور، مدل GGUF و متن گزارش امنیتی را مشخص کن."
            )
            return
        self.persist()
        self.answer.clear()
        self.answer.setPlainText("در حال تحلیل محلی گزارش امنیتی...\n")
        try:
            self.ai.start(engine, model, report)
        except (OSError, RuntimeError, ValueError) as exc:
            QMessageBox.critical(self, "اجرای موتور ناموفق بود", str(exc))
            self.answer.setPlainText(str(exc))
            return
        self.analyze_button.setEnabled(False)
        self.stop_button.setEnabled(True)

    def append_output(self, chunk):
        cursor = self.answer.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        self.answer.setTextCursor(cursor)
        self.answer.insertPlainText(chunk)

    def on_finished(self, _code, status):
        self.analyze_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.answer.appendPlainText(f"\n\n[پایان تحلیل: {status}]")

    def stop(self):
        self.ai.stop()
        self.analyze_button.setEnabled(True)
        self.stop_button.setEnabled(False)
