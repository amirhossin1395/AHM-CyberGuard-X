# Copyright © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — legal and defensive use only.
from PySide6.QtWidgets import QLabel, QPlainTextEdit, QPushButton, QVBoxLayout, QWidget

from native_bridge import NativeEngine


class NativeEngineTab(QWidget):
    def __init__(self):
        super().__init__()
        self.engine = NativeEngine()
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        refresh = QPushButton("بررسی موتور بومی")
        refresh.clicked.connect(self.refresh)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("موتور بومی C/C++ متصل از طریق رابط C ABI"))
        layout.addWidget(refresh)
        layout.addWidget(self.output, 1)
        self.refresh()

    def refresh(self):
        info = self.engine.get_info()
        if not info["available"]:
            self.output.setPlainText(
                "موتور C++ هنوز در دسترس نیست.\n"
                f"وضعیت: {info.get('error', 'خطای نامشخص')}\n\n"
                "برای ساخت در ویندوز، CMake و Visual Studio C++ Build Tools لازم است.\n"
                "سپس پوشه native را با CMake پیکربندی و Build کنید."
            )
            return
        lines = [
            "وضعیت: متصل و فعال",
            f"نسخه موتور: {info['version']}",
            f"سیستم‌عامل گزارش‌شده توسط C++: {info['os']}",
            f"معماری: {info['architecture']}",
            f"پردازنده منطقی: {info['logical_cpus']}",
            f"معماری اشاره‌گر: {info['pointer_bits']} بیت",
            f"مسیر کتابخانه: {info['library_path']}",
        ]
        self.output.setPlainText("\n".join(lines))
