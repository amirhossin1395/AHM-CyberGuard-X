# Copyright © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — local-only defensive AI.
"""Local llama.cpp runner. No network client or remote API is used."""

import json
import os
import shutil
from pathlib import Path

from PySide6.QtCore import QObject, QProcess, Signal


ROOT = Path(__file__).resolve().parent
CONFIG_DIR = ROOT / "config"
CONFIG_FILE = CONFIG_DIR / "local_ai.json"


def load_config():
    try:
        data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def save_config(data):
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_FILE.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def find_llama_cli():
    configured = load_config().get("llama_cli", "")
    candidates = [
        configured,
        shutil.which("llama-cli"),
        shutil.which("llama-cli.exe"),
        str(ROOT / "llama.cpp" / "build" / "bin" / "Release" / "llama-cli.exe"),
        str(ROOT / "llama.cpp" / "build" / "bin" / "llama-cli.exe"),
    ]
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return str(Path(candidate).resolve())
    return ""


class LocalAI(QObject):
    output_ready = Signal(str)
    finished = Signal(int, str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.process = QProcess(self)
        self.process.setProcessChannelMode(QProcess.MergedChannels)
        self.process.readyReadStandardOutput.connect(self._read_output)
        self.process.finished.connect(self._finished)
        self.process.errorOccurred.connect(self._process_error)

    @property
    def running(self):
        return self.process.state() != QProcess.NotRunning

    def start(self, executable, model_path, question, max_tokens=384, mode="security"):
        if self.running:
            raise RuntimeError("یک درخواست هوش مصنوعی در حال اجراست.")
        executable = str(Path(executable).expanduser())
        model_path = str(Path(model_path).expanduser())
        if not Path(executable).is_file():
            raise FileNotFoundError("فایل llama-cli پیدا نشد.")
        if not Path(model_path).is_file() or Path(model_path).suffix.lower() != ".gguf":
            raise FileNotFoundError("یک فایل مدل محلی با پسوند GGUF انتخاب کنید.")

        if mode == "chat":
            system_prompt = (
                "You are AHM CyberGuard X, a helpful offline assistant. "
                "Answer in Persian unless the user requests another language. "
                "Help with general questions, learning, and programming. "
                "For cybersecurity topics, provide defensive and authorized guidance only. "
                "Do not provide instructions for unauthorized access, exploitation, "
                "credential theft, malware, stealth, evasion, persistence, or disruption. "
                "Be clear about uncertainty and never claim to have performed actions "
                "outside this conversation."
            )
            prompt = (
                f"{system_prompt}\\n\\n"
                f"{question}\\n\\nAssistant:"
            )
            temperature = "0.7"
        else:
            system_prompt = (
                "You are AHM CyberGuard X Security Analyzer, an offline defensive "
                "security analysis engine. Answer in Persian unless the user asks "
                "for another language. Analyze only supplied scan reports, logs, "
                "packet-capture summaries, and configuration text for systems the "
                "user owns or is authorized to assess. Return concise findings, "
                "severity rationale, evidence from supplied input, and defensive "
                "remediation. Do not provide instructions for unauthorized access, "
                "exploitation, credential theft, malware, stealth, evasion, "
                "persistence, or disruption. Never claim you ran a scan or inspected "
                "a file; you only analyze supplied text. Do not execute commands."
            )
            prompt = (
                f"{system_prompt}\\n\\n"
                f"Supplied security data:\\n{question}\\n\\n"
                "Give a clear, practical, defensive answer. State uncertainty when needed."
            )
            temperature = "0.3"
        args = [
            "-m", model_path,
            "-p", prompt,
            "-n", str(max(64, min(int(max_tokens), 768))),
            "--temp", temperature,
            "--no-display-prompt",
            "--simple-io",
        ]
        self.process.start(executable, args)

    def stop(self):
        if self.running:
            self.process.terminate()
            if not self.process.waitForFinished(1200):
                self.process.kill()

    def _read_output(self):
        raw = bytes(self.process.readAllStandardOutput())
        if raw:
            self.output_ready.emit(raw.decode("utf-8", errors="replace"))

    def _finished(self, exit_code, exit_status):
        self._read_output()
        status = "موفق" if int(exit_code) == 0 else "با خطا متوقف شد"
        self.finished.emit(int(exit_code), status)

    def _process_error(self, _error):
        self.output_ready.emit("\nخطای اجرای موتور محلی: " + self.process.errorString() + "\n")
