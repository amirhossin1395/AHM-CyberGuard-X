# © 2026 AmirHosseinHajiMoradkhani
"""Read-only Linux security posture snapshot for AHM CyberGuard X."""
import json
import platform
import shutil
import subprocess
from pathlib import Path


def _read_os_release():
    data = {}
    try:
        for line in Path("/etc/os-release").read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.startswith("#"):
                key, value = line.split("=", 1)
                data[key] = value.strip().strip('"')
    except OSError:
        pass
    return data


def _probe(args, timeout=8):
    exe = shutil.which(args[0])
    if not exe:
        return {"available": False, "status": "not-installed"}
    try:
        result = subprocess.run([exe, *args[1:]], capture_output=True, text=True,
                                errors="replace", timeout=timeout, check=False)
        return {"available": True, "returncode": result.returncode,
                "output": (result.stdout or result.stderr).strip()[:4000]}
    except (OSError, subprocess.SubprocessError) as exc:
        return {"available": True, "error": str(exc)}


def collect_linux_audit():
    """Collect local, read-only status. No settings are changed."""
    checks = {
        "apparmor": _probe(["systemctl", "is-active", "apparmor"]),
        "ufw": _probe(["ufw", "status"]),
        "nftables": _probe(["nft", "list", "ruleset"]),
        "fail2ban": _probe(["systemctl", "is-active", "fail2ban"]),
        "secure_boot": _probe(["mokutil", "--sb-state"]),
    }
    return {
        "platform": platform.platform(),
        "distribution": _read_os_release(),
        "kernel": platform.release(),
        "architecture": platform.machine(),
        "security_checks": checks,
        "scope": "local read-only posture snapshot; no configuration changed",
        "note": "Some checks may report permission limits or missing optional tools.",
    }


try:
    from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QPlainTextEdit, QMessageBox
except ImportError:  # CLI remains usable without the GUI dependency.
    QWidget = object


if QWidget is not object:
    class LinuxAuditTab(QWidget):
        def __init__(self):
            super().__init__()
            self.output = QPlainTextEdit()
            self.output.setReadOnly(True)
            refresh = QPushButton("اجرای ممیزی فقط‌خواندنی لینوکس")
            save = QPushButton("ذخیره گزارش JSON")
            row = QHBoxLayout()
            row.addWidget(refresh)
            row.addWidget(save)
            layout = QVBoxLayout(self)
            layout.addWidget(QLabel("ممیزی محلی لینوکس: AppArmor، فایروال، Fail2ban و Secure Boot"))
            layout.addLayout(row)
            layout.addWidget(self.output, 1)
            refresh.clicked.connect(self.refresh)
            save.clicked.connect(self.save_report)
            self.last_report = {}
            self.refresh()

        def refresh(self):
            self.last_report = collect_linux_audit()
            self.output.setPlainText(json.dumps(self.last_report, ensure_ascii=False, indent=2))

        def save_report(self):
            from PySide6.QtWidgets import QFileDialog
            filename, _ = QFileDialog.getSaveFileName(self, "ذخیره گزارش", "linux-audit.json", "JSON (*.json)")
            if filename:
                Path(filename).write_text(json.dumps(self.last_report, ensure_ascii=False, indent=2), encoding="utf-8")
                QMessageBox.information(self, "ذخیره شد", "گزارش JSON ذخیره شد.")
else:
    class LinuxAuditTab:
        def __init__(self, *args, **kwargs):
            raise RuntimeError("PySide6 is required for the Linux GUI.")
