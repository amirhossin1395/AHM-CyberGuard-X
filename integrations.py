# © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — For legal and ethical use only.
import os
import shutil
import subprocess
from pathlib import Path

from PySide6.QtCore import QProcess
from PySide6.QtGui import QTextCursor
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QPlainTextEdit, QFileDialog, QMessageBox
)


def find_tool(name, candidates=()):
    found = shutil.which(name)
    if found:
        return found
    for candidate in candidates:
        path = Path(candidate)
        if path.is_file():
            return str(path)
    return None


class IntegrationsTab(QWidget):
    """تشخیص ابزارهای نصب‌شده و اجرای قابلیت‌های محدود به دستگاه محلی."""

    def __init__(self):
        super().__init__()
        self.nmap = find_tool("nmap", (
            r"C:\Program Files (x86)\Nmap\nmap.exe",
            r"C:\Program Files\Nmap\nmap.exe",
        ))
        self.tshark = find_tool("tshark", (
            r"C:\Program Files\Wireshark\tshark.exe",
            r"C:\Program Files (x86)\Wireshark\tshark.exe",
        ))
        self.proc = QProcess(self)
        self.proc.setProcessChannelMode(QProcess.MergedChannels)
        self.proc.readyReadStandardOutput.connect(self.read_output)
        self.proc.finished.connect(self.finished)

        self.status = QPlainTextEdit()
        self.status.setReadOnly(True)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.scan_button = QPushButton("بررسی امنیتی localhost با Nmap")
        self.capture_button = QPushButton("تحلیل فایل ضبط‌شده با TShark")
        refresh = QPushButton("تشخیص دوباره ابزارها")

        row = QHBoxLayout()
        row.addWidget(self.scan_button)
        row.addWidget(self.capture_button)
        row.addWidget(refresh)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("اتصال خودکار به ابزارهای نصب‌شده"))
        layout.addWidget(self.status)
        layout.addLayout(row)
        layout.addWidget(QLabel("خروجی واقعی ابزارها"))
        layout.addWidget(self.output, 1)

        self.scan_button.clicked.connect(self.scan_localhost)
        self.capture_button.clicked.connect(self.analyze_capture)
        refresh.clicked.connect(self.detect_tools)
        self.detect_tools()

    def detect_tools(self):
        self.nmap = find_tool("nmap", (
            r"C:\Program Files (x86)\Nmap\nmap.exe",
            r"C:\Program Files\Nmap\nmap.exe",
        ))
        self.tshark = find_tool("tshark", (
            r"C:\Program Files\Wireshark\tshark.exe",
            r"C:\Program Files (x86)\Wireshark\tshark.exe",
        ))
        lines = []
        for label, path in (("Nmap", self.nmap), ("TShark / Wireshark", self.tshark)):
            if not path:
                lines.append(f"{label}: نصب یا در PATH پیدا نشد")
                continue
            try:
                flag = "--version" if label == "Nmap" else "-v"
                result = subprocess.run(
                    [path, flag], capture_output=True, text=True,
                    timeout=5, errors="replace"
                )
                version = (result.stdout or result.stderr).splitlines()
                lines.append(f"{label}: شناسایی شد\nمسیر: {path}\nنسخه: {version[0] if version else 'نامشخص'}")
            except Exception as exc:
                lines.append(f"{label}: پیدا شد، اما خواندن نسخه ناموفق بود: {exc}")
        self.status.setPlainText("\n\n".join(lines))
        self.scan_button.setEnabled(bool(self.nmap) and self.proc.state() == QProcess.NotRunning)
        self.capture_button.setEnabled(bool(self.tshark) and self.proc.state() == QProcess.NotRunning)

    def scan_localhost(self):
        if not self.nmap:
            QMessageBox.warning(self, "Nmap پیدا نشد", "ابتدا Nmap را نصب کنید.")
            return
        if self.proc.state() != QProcess.NotRunning:
            return
        self.output.clear()
        self.output.appendPlainText("در حال بررسی فقط دستگاه خودتان: 127.0.0.1")
        self.proc.start(self.nmap, ["-sV", "-T3", "127.0.0.1"])
        self.set_running(True)

    def analyze_capture(self):
        if not self.tshark:
            QMessageBox.warning(self, "TShark پیدا نشد", "Wireshark همراه TShark نصب نشده است.")
            return
        if self.proc.state() != QProcess.NotRunning:
            return
        filename, _ = QFileDialog.getOpenFileName(
            self, "انتخاب فایل ضبط شبکه", "", "Capture files (*.pcap *.pcapng);;All files (*)"
        )
        if not filename:
            return
        self.output.clear()
        self.output.appendPlainText(f"تحلیل حداکثر ۱۰۰ بسته از فایل: {filename}\n")
        args = ["-r", filename, "-c", "100", "-T", "fields",
                "-e", "frame.number", "-e", "frame.time",
                "-e", "ip.src", "-e", "ip.dst", "-e", "_ws.col.Protocol",
                "-e", "_ws.col.Info"]
        self.proc.start(self.tshark, args)
        self.set_running(True)

    def read_output(self):
        data = bytes(self.proc.readAllStandardOutput()).decode("utf-8", errors="replace")
        self.output.moveCursor(QTextCursor.End)
        self.output.insertPlainText(data)

    def set_running(self, running):
        self.scan_button.setEnabled(not running and bool(self.nmap))
        self.capture_button.setEnabled(not running and bool(self.tshark))

    def finished(self, *_):
        self.output.appendPlainText("\n[اجرای ابزار پایان یافت]")
        self.set_running(False)

    def closeEvent(self, event):
        if self.proc.state() != QProcess.NotRunning:
            self.proc.terminate()
            if not self.proc.waitForFinished(1500):
                self.proc.kill()
        super().closeEvent(event)



class CommandLibraryTab(QWidget):
    """Searchable launcher for vetted local diagnostic profiles."""
    def __init__(self):
        super().__init__()
        from PySide6.QtWidgets import QLineEdit, QListWidget, QListWidgetItem
        from command_catalog import search_profiles
        self.search_profiles = search_profiles
        self.QListWidgetItem = QListWidgetItem
        self.search = QLineEdit()
        self.search.setPlaceholderText("جست‌وجوی ابزار، دسته یا قابلیت...")
        self.list = QListWidget()
        self.details = QPlainTextEdit()
        self.details.setReadOnly(True)
        self.run_button = QPushButton("اجرای پروفایل انتخاب‌شده")
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.proc = QProcess(self)
        self.proc.setProcessChannelMode(QProcess.MergedChannels)
        self.proc.readyReadStandardOutput.connect(self.read_output)
        self.proc.finished.connect(self.finished)
        self.capture_path = ""

        choose = QPushButton("انتخاب فایل ضبط برای TShark")
        refresh_help = QPushButton("نمایش راهنمای واقعی Nmap")
        top = QHBoxLayout()
        top.addWidget(choose)
        top.addWidget(refresh_help)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("کتابخانه جست‌وجوپذیر فرمان‌ها و پروفایل‌های تأییدشده"))
        layout.addWidget(self.search)
        layout.addWidget(self.list, 2)
        layout.addWidget(self.details)
        layout.addLayout(top)
        layout.addWidget(self.run_button)
        layout.addWidget(QLabel("خروجی زنده"))
        layout.addWidget(self.output, 2)

        self.search.textChanged.connect(self.populate)
        self.list.currentRowChanged.connect(self.show_details)
        self.run_button.clicked.connect(self.run_selected)
        choose.clicked.connect(self.choose_capture)
        refresh_help.clicked.connect(self.show_nmap_help)
        self.populate()

    def populate(self):
        self.list.clear()
        self.items = self.search_profiles(self.search.text())
        for item in self.items:
            self.list.addItem(f"[{item.tool}] {item.category} | {item.name}")
        if self.items:
            self.list.setCurrentRow(0)
        else:
            self.details.setPlainText("موردی پیدا نشد.")

    def show_details(self, row):
        if row < 0 or row >= len(self.items):
            return
        item = self.items[row]
        self.details.setPlainText(
            f"{item.name}\nابزار: {item.tool}\nدسته: {item.category}\n"
            f"توضیح: {item.description}\nآرگومان‌ها: {' '.join(item.args)}"
        )

    def choose_capture(self):
        name, _ = QFileDialog.getOpenFileName(
            self, "انتخاب فایل ضبط", "", "Capture files (*.pcap *.pcapng)"
        )
        if name:
            self.capture_path = name
            QMessageBox.information(self, "فایل انتخاب شد", "فایل ضبط برای پروفایل‌های TShark انتخاب شد.")

    def show_nmap_help(self):
        from command_catalog import nmap_help
        self.output.setPlainText(nmap_help())

    def run_selected(self):
        row = self.list.currentRow()
        if row < 0 or row >= len(self.items):
            return
        if self.proc.state() != QProcess.NotRunning:
            QMessageBox.warning(self, "در حال اجرا", "ابتدا اجرای فعلی را متوقف یا تمام کنید.")
            return
        item = self.items[row]
        if item.tool == "Nmap":
            exe = find_tool("nmap", (
                r"C:\Program Files (x86)\Nmap\nmap.exe",
                r"C:\Program Files\Nmap\nmap.exe",
            ))
            if not exe:
                QMessageBox.warning(self, "Nmap پیدا نشد", "Nmap نصب نیست یا در PATH قرار ندارد.")
                return
            program = exe
            args = list(item.args)
        else:
            exe = find_tool("tshark", (
                r"C:\Program Files\Wireshark\tshark.exe",
                r"C:\Program Files (x86)\Wireshark\tshark.exe",
            ))
            if not exe:
                QMessageBox.warning(self, "TShark پیدا نشد", "Wireshark همراه TShark نصب نیست.")
                return
            if not self.capture_path:
                QMessageBox.warning(self, "فایل لازم است", "ابتدا فایل PCAP یا PCAPNG خودتان را انتخاب کنید.")
                return
            program = exe
            args = [self.capture_path if arg == "{capture}" else arg for arg in item.args]
        self.output.clear()
        self.output.appendPlainText(f"اجرای واقعی: {program} {' '.join(args)}\n")
        self.proc.start(program, args)
        self.run_button.setEnabled(False)

    def read_output(self):
        data = bytes(self.proc.readAllStandardOutput()).decode("utf-8", errors="replace")
        self.output.moveCursor(QTextCursor.End)
        self.output.insertPlainText(data)

    def finished(self, *_):
        self.output.appendPlainText("\n[پایان اجرای فرمان]")
        self.run_button.setEnabled(True)
