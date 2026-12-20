# © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — Android read-only security inventory.
import json
import os
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from PySide6.QtCore import QProcess
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit,
    QPlainTextEdit, QFileDialog, QMessageBox, QInputDialog
)


class AndroidSecurityTab(QWidget):
    """Read-only Android inventory over USB ADB or Android 11+ wireless pairing."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.adb_path = shutil.which("adb") or ""
        self.device = ""
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("نتیجه واقعی بررسی گوشی اینجا نمایش داده می‌شود.")

        self.adb_label = QLabel(self.adb_path or "ADB پیدا نشد")
        choose_adb = QPushButton("انتخاب ADB")
        detect = QPushButton("بررسی دستگاه‌ها")
        self.address = QLineEdit()
        self.address.setPlaceholderText("آدرس جفت‌سازی، نمونه: 192.168.1.20:37123")
        pair = QPushButton("جفت‌سازی بی‌سیم")
        self.connect_address = QLineEdit()
        self.connect_address.setPlaceholderText("آدرس اتصال، نمونه: 192.168.1.20:41235")
        connect = QPushButton("اتصال بی‌سیم")
        inspect = QPushButton("ممیزی دستگاه انتخاب‌شده")
        save = QPushButton("ذخیره گزارش JSON")

        top = QHBoxLayout()
        top.addWidget(self.adb_label, 1)
        top.addWidget(choose_adb)
        top.addWidget(detect)
        pair_row = QHBoxLayout()
        pair_row.addWidget(self.address, 1)
        pair_row.addWidget(pair)
        conn_row = QHBoxLayout()
        conn_row.addWidget(self.connect_address, 1)
        conn_row.addWidget(connect)
        actions = QHBoxLayout()
        actions.addWidget(inspect)
        actions.addWidget(save)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Android Security Lab | بررسی فقط‌خواندنی از طریق USB و Wireless ADB"))
        layout.addLayout(top)
        layout.addWidget(QLabel("Wireless Debugging در تنظیمات توسعه‌دهندگان گوشی را خودت فعال کن؛ کد جفت‌سازی را فقط در پنجره محلی وارد کن."))
        layout.addLayout(pair_row)
        layout.addLayout(conn_row)
        layout.addLayout(actions)
        layout.addWidget(self.output, 1)

        choose_adb.clicked.connect(self.choose_adb)
        detect.clicked.connect(self.detect_devices)
        pair.clicked.connect(self.pair_wireless)
        connect.clicked.connect(self.connect_wireless)
        inspect.clicked.connect(self.inspect_device)
        save.clicked.connect(self.save_report)
        self.last_report = {}

        if self.adb_path:
            self.output.appendPlainText("ADB پیدا شد. گوشی را با USB وصل کن و USB debugging را با تأیید خودت فعال کن.")
        else:
            self.output.appendPlainText("ADB نصب نیست یا در PATH قرار ندارد. Android Platform Tools را نصب یا adb.exe را انتخاب کن.")

    def choose_adb(self):
        path, _ = QFileDialog.getOpenFileName(self, "انتخاب adb.exe", "", "ADB executable (adb.exe);;All files (*)")
        if path:
            self.adb_path = path
            self.adb_label.setText(path)
            self.output.appendPlainText("مسیر ADB تنظیم شد.")

    def run_adb(self, args, timeout=25):
        if not self.adb_path or not os.path.isfile(self.adb_path):
            raise RuntimeError("مسیر adb معتبر نیست. adb.exe را انتخاب کن.")
        result = subprocess.run(
            [self.adb_path, *args], capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=timeout, shell=False
        )
        if result.returncode != 0:
            message = (result.stderr or result.stdout).strip()
            raise RuntimeError(message or f"ADB exit code: {result.returncode}")
        return result.stdout.strip()

    def detect_devices(self):
        try:
            raw = self.run_adb(["devices", "-l"])
            rows = [line.strip() for line in raw.splitlines()[1:] if line.strip() and not line.startswith("*")]
            ready = [line.split()[0] for line in rows if len(line.split()) >= 2 and line.split()[1] == "device"]
            self.output.appendPlainText("\nدستگاه‌های ADB:\n" + (raw or "هیچ دستگاهی پیدا نشد."))
            if ready:
                self.device = ready[0]
                self.output.appendPlainText(f"دستگاه انتخاب‌شده: {self.device}")
            elif rows:
                self.output.appendPlainText("دستگاه پیدا شد اما هنوز مجوز اتصال نداده یا آفلاین است.")
        except Exception as exc:
            QMessageBox.warning(self, "خطای ADB", str(exc))

    def pair_wireless(self):
        addr = self.address.text().strip()
        if not addr or ":" not in addr:
            QMessageBox.warning(self, "آدرس نامعتبر", "آدرس جفت‌سازی را از صفحه Wireless debugging گوشی وارد کن.")
            return
        code, ok = QInputDialog.getText(self, "کد جفت‌سازی اندروید", "کد موقتی نمایش‌داده‌شده روی گوشی:")
        if not ok or not code.strip():
            return
        try:
            result = self.run_adb(["pair", addr, code.strip()], timeout=35)
            self.output.appendPlainText("\nنتیجه جفت‌سازی:\n" + result)
        except Exception as exc:
            QMessageBox.warning(self, "جفت‌سازی ناموفق", str(exc))

    def connect_wireless(self):
        addr = self.connect_address.text().strip()
        if not addr or ":" not in addr:
            QMessageBox.warning(self, "آدرس نامعتبر", "آدرس اتصال را از صفحه Wireless debugging گوشی وارد کن.")
            return
        try:
            result = self.run_adb(["connect", addr], timeout=20)
            self.output.appendPlainText("\nاتصال بی‌سیم:\n" + result)
            self.device = addr
        except Exception as exc:
            QMessageBox.warning(self, "اتصال ناموفق", str(exc))

    def inspect_device(self):
        if not self.device:
            self.detect_devices()
        if not self.device:
            QMessageBox.information(self, "دستگاهی انتخاب نشده", "ابتدا گوشی را با USB یا Wireless ADB متصل کن.")
            return
        try:
            def shell(command):
                return self.run_adb(["-s", self.device, "shell", *command.split()], timeout=35)

            props = {
                "سازنده": shell(["getprop", "ro.product.manufacturer"]),
                "مدل": shell(["getprop", "ro.product.model"]),
                "نسخه اندروید": shell(["getprop", "ro.build.version.release"]),
                "سطح API": shell(["getprop", "ro.build.version.sdk"]),
                "وصله امنیتی": shell(["getprop", "ro.build.version.security_patch"]),
                "اثر انگشت ساخت": shell(["getprop", "ro.build.fingerprint"]),
                "وضعیت رمزگذاری": shell(["getprop", "ro.crypto.state"]),
                "نوع رمزگذاری": shell(["getprop", "ro.crypto.type"]),
            }
            packages_raw = self.run_adb(["-s", self.device, "shell", "pm", "list", "packages", "-3"], timeout=45)
            packages = sorted(line.replace("package:", "", 1) for line in packages_raw.splitlines() if line.startswith("package:"))
            battery = self.run_adb(["-s", self.device, "shell", "dumpsys", "battery"], timeout=20)
            self.last_report = {
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "device_id": self.device,
                "connection": "wireless" if ":" in self.device else "usb",
                "properties": props,
                "third_party_packages": packages,
                "battery_summary": battery[:5000],
                "scope": "read-only inventory; no settings changed",
            }
            lines = ["گزارش ممیزی فقط‌خواندنی اندروید", f"شناسه دستگاه: {self.device}", ""]
            lines += [f"{k}: {v or 'نامشخص'}" for k, v in props.items()]
            lines += ["", f"تعداد برنامه‌های شخص ثالث: {len(packages)}", *packages[:250], "", "وضعیت باتری:", battery[:2500]]
            self.output.setPlainText("\n".join(lines))
        except Exception as exc:
            QMessageBox.warning(self, "ممیزی ناموفق", str(exc))

    def save_report(self):
        if not self.last_report:
            QMessageBox.information(self, "گزارشی موجود نیست", "ابتدا ممیزی دستگاه را اجرا کن.")
            return
        path, _ = QFileDialog.getSaveFileName(self, "ذخیره گزارش", "android-security-report.json", "JSON (*.json)")
        if not path:
            return
        try:
            Path(path).write_text(json.dumps(self.last_report, ensure_ascii=False, indent=2), encoding="utf-8")
            self.output.appendPlainText(f"\nگزارش ذخیره شد: {path}")
        except OSError as exc:
            QMessageBox.critical(self, "خطای ذخیره", str(exc))
