# © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — For legal and ethical use only.
import sys
import os
import hashlib
import socket
import platform
from pathlib import Path

from PySide6.QtCore import QProcess, Qt
from PySide6.QtGui import QTextCursor
from integrations import IntegrationsTab, CommandLibraryTab
from native_engine_tab import NativeEngineTab
from local_ai_tab import LocalAITab
from android_security import AndroidSecurityTab
from network_audit import NetworkAuditTab
if os.name == "nt":
    from windows_audit import WindowsAuditTab
else:
    from linux_audit import LinuxAuditTab

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QTabWidget, QPlainTextEdit, QLineEdit,
    QFileDialog, QMessageBox
)

APP_NAME = "AHM CyberGuard X™ ©"


class TerminalTab(QWidget):
    def __init__(self, title, program, args=None, parent=None):
        super().__init__(parent)
        self.process = QProcess(self)
        self.process.setProcessChannelMode(QProcess.MergedChannels)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("خروجی واقعی ترمینال اینجا نمایش داده می‌شود...")
        self.command = QLineEdit()
        self.command.setPlaceholderText("دستور را وارد کنید و Enter بزنید")
        self.send = QPushButton("اجرا")
        self.stop = QPushButton("توقف فرایند")
        self.stop.setEnabled(False)
        buttons = QHBoxLayout()
        buttons.addWidget(self.command, 1)
        buttons.addWidget(self.send)
        buttons.addWidget(self.stop)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(f"ترمینال واقعی {title}"))
        layout.addWidget(self.output, 1)
        layout.addLayout(buttons)
        self.program = program
        self.args = args or []
        self.send.clicked.connect(self.write_command)
        self.command.returnPressed.connect(self.write_command)
        self.stop.clicked.connect(self.stop_process)
        self.process.readyReadStandardOutput.connect(self.read_output)
        self.process.finished.connect(self.finished)
        self.start_shell()

    def start_shell(self):
        self.process.start(self.program, self.args)
        if not self.process.waitForStarted(3000):
            self.output.appendPlainText("خطا در اجرای ترمینال: " + self.process.errorString())
            return
        self.stop.setEnabled(True)
        self.output.appendPlainText(f"فرایند واقعی آغاز شد: {self.program}")

    def write_command(self):
        if self.process.state() != QProcess.Running:
            self.output.appendPlainText("ترمینال فعال نیست.")
            return
        self.process.write((self.command.text() + "\n").encode("utf-8", errors="replace"))
        self.command.clear()

    def read_output(self):
        data = bytes(self.process.readAllStandardOutput())
        cursor = self.output.textCursor()
        cursor.movePosition(QTextCursor.End)
        self.output.setTextCursor(cursor)
        self.output.insertPlainText(data.decode("utf-8", errors="replace"))

    def stop_process(self):
        if self.process.state() != QProcess.NotRunning:
            self.process.terminate()
            if not self.process.waitForFinished(1500):
                self.process.kill()
        self.stop.setEnabled(False)

    def finished(self, *_):
        self.stop.setEnabled(False)
        self.output.appendPlainText("\n[فرایند پایان یافت]")

    def closeEvent(self, event):
        self.stop_process()
        super().closeEvent(event)


class SystemTab(QWidget):
    def __init__(self):
        super().__init__()
        self.info = QPlainTextEdit()
        self.info.setReadOnly(True)
        refresh = QPushButton("بررسی دوباره سیستم")
        refresh.clicked.connect(self.refresh)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("اطلاعات واقعی سیستم و شبکه محلی"))
        layout.addWidget(refresh)
        layout.addWidget(self.info, 1)
        self.refresh()

    def refresh(self):
        lines = [
            f"سیستم‌عامل: {platform.platform()}",
            f"پردازنده: {platform.processor() or 'نامشخص'}",
            f"نام رایانه: {platform.node()}",
            f"نسخه Python: {platform.python_version()}",
            f"نام میزبان: {socket.gethostname()}",
        ]
        try:
            lines.append(f"IP محلی: {socket.gethostbyname(socket.gethostname())}")
        except OSError:
            lines.append("IP محلی: قابل تشخیص نیست")
        try:
            import psutil
            lines += ["", "پردازش‌های فعال (۲۰ مورد نخست):"]
            for p in list(psutil.process_iter(["pid", "name", "username"]))[:20]:
                d = p.info
                lines.append(f"PID {d.get('pid')} | {d.get('name')} | {d.get('username')}")
            lines += ["", "اتصالات شبکه:"]
            for c in psutil.net_connections(kind="inet")[:30]:
                local = f"{c.laddr.ip}:{c.laddr.port}" if c.laddr else "-"
                remote = f"{c.raddr.ip}:{c.raddr.port}" if c.raddr else "-"
                lines.append(f"{c.status:12} {local} -> {remote}")
        except Exception as exc:
            lines.append(f"برای جزئیات بیشتر psutil لازم است: {exc}")
        self.info.setPlainText("\n".join(lines))


class FileHashTab(QWidget):
    def __init__(self):
        super().__init__()
        self.path = QLineEdit()
        self.path.setReadOnly(True)
        choose = QPushButton("انتخاب فایل")
        calc = QPushButton("محاسبه SHA-256")
        self.result = QPlainTextEdit()
        self.result.setReadOnly(True)
        row = QHBoxLayout()
        row.addWidget(self.path, 1)
        row.addWidget(choose)
        layout = QVBoxLayout(self)
        layout.addLayout(row)
        layout.addWidget(calc)
        layout.addWidget(self.result, 1)
        choose.clicked.connect(self.choose_file)
        calc.clicked.connect(self.calculate)

    def choose_file(self):
        name, _ = QFileDialog.getOpenFileName(self, "انتخاب فایل")
        if name:
            self.path.setText(name)

    def calculate(self):
        name = self.path.text()
        if not name or not os.path.isfile(name):
            QMessageBox.warning(self, "فایل انتخاب نشده", "ابتدا یک فایل معتبر انتخاب کنید.")
            return
        digest = hashlib.sha256()
        try:
            with open(name, "rb") as f:
                for chunk in iter(lambda: f.read(1024 * 1024), b""):
                    digest.update(chunk)
            p = Path(name)
            self.result.setPlainText(f"نام: {p.name}\nاندازه: {p.stat().st_size:,} بایت\nSHA-256:\n{digest.hexdigest()}")
        except OSError as exc:
            QMessageBox.critical(self, "خطا", str(exc))


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.resize(1100, 720)
        self.setLayoutDirection(Qt.RightToLeft)
        tabs = QTabWidget()
        tabs.addTab(SystemTab(), "بررسی سیستم")
        tabs.addTab(FileHashTab(), "تحلیل فایل")
        tabs.addTab(IntegrationsTab(), "ابزارهای امنیتی")
        tabs.addTab(CommandLibraryTab(), "کتابخانه فرمان‌ها")
        tabs.addTab(NativeEngineTab(), "موتور بومی C/C++")
        tabs.addTab(LocalAITab(), "هوش مصنوعی آفلاین")
        if os.name == "nt":
            tabs.addTab(WindowsAuditTab(), "ممیزی امنیت ویندوز")
        else:
            tabs.addTab(LinuxAuditTab(), "ممیزی امنیت لینوکس")
        tabs.addTab(AndroidSecurityTab(), "آزمایشگاه امنیت اندروید")
        tabs.addTab(NetworkAuditTab(), "ممیزی شبکه محلی")
        self.terminals = []
        if os.name == "nt":
            self.terminals.extend([
                TerminalTab("PowerShell", "powershell.exe", ["-NoLogo", "-NoProfile", "-NoExit"]),
                TerminalTab("CMD", "cmd.exe", ["/Q"]),
            ])
        else:
            import shutil
            shells = []
            for name in ("bash", "zsh"):
                path = shutil.which(name)
                if path:
                    shells.append((name, path, ["-i"]))
            for name, path, args in shells:
                self.terminals.append(TerminalTab(name, path, args))
        self.terminals.append(TerminalTab("Python", sys.executable, ["-i", "-u"]))
        for terminal in self.terminals:
            tabs.addTab(terminal, "ترمینال")
        note = QLabel("AHM CyberGuard X™ © | فقط برای استفاده قانونی و اخلاقی؛ فقط دستگاه‌ها و شبکه‌های دارای مجوز.")
        note.setWordWrap(True)
        note.setStyleSheet("padding:10px; color:#b45309;")
        central = QWidget()
        layout = QVBoxLayout(central)
        layout.addWidget(note)
        layout.addWidget(tabs, 1)
        self.setCentralWidget(central)

    def closeEvent(self, event):
        for terminal in self.terminals:
            terminal.stop_process()
        event.accept()


def main():
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
