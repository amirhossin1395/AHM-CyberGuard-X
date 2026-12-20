# © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — read-only local Windows security audit.
"""Read-only Windows security posture checks. No remote targets or configuration changes."""

import json
import shutil

from PySide6.QtCore import QProcess
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QPlainTextEdit, QMessageBox, QFileDialog
)


POWERSHELL_AUDIT = r"""
$ErrorActionPreference = 'Stop'
$result = [ordered]@{
  collected_at = (Get-Date).ToString('o')
  computer = $env:COMPUTERNAME
  defender = $null
  firewall = @()
  services = @()
  bitlocker = $null
  notes = @()
}
try {
  $d = Get-MpComputerStatus
  $result.defender = [ordered]@{
    AMServiceEnabled = $d.AMServiceEnabled
    AntivirusEnabled = $d.AntivirusEnabled
    RealTimeProtectionEnabled = $d.RealTimeProtectionEnabled
    BehaviorMonitorEnabled = $d.BehaviorMonitorEnabled
    IoavProtectionEnabled = $d.IoavProtectionEnabled
    AntivirusSignatureLastUpdated = "$($d.AntivirusSignatureLastUpdated)"
  }
} catch { $result.notes += "Defender status unavailable: $($_.Exception.Message)" }
try {
  $result.firewall = @(Get-NetFirewallProfile | ForEach-Object {
    [ordered]@{ Name=$_.Name; Enabled=$_.Enabled; DefaultInboundAction="$($_.DefaultInboundAction)"; DefaultOutboundAction="$($_.DefaultOutboundAction)" }
  })
} catch { $result.notes += "Firewall profile status unavailable: $($_.Exception.Message)" }
try {
  $result.services = @(Get-Service -Name WinDefend,mpssvc -ErrorAction SilentlyContinue | ForEach-Object {
    [ordered]@{ Name=$_.Name; Status="$($_.Status)"; StartType="$($_.StartType)" }
  })
} catch { $result.notes += "Security service status unavailable: $($_.Exception.Message)" }
try {
  $bl = Get-BitLockerVolume -ErrorAction Stop
  $result.bitlocker = @($bl | ForEach-Object {
    [ordered]@{ MountPoint=$_.MountPoint; VolumeStatus="$($_.VolumeStatus)"; ProtectionStatus="$($_.ProtectionStatus)" }
  })
} catch { $result.notes += "BitLocker status unavailable or unsupported: $($_.Exception.Message)" }
$result | ConvertTo-Json -Depth 5 -Compress
"""


class WindowsAuditTab(QWidget):
    """Collect a small, read-only snapshot of local Windows security settings."""

    def __init__(self):
        super().__init__()
        self.process = QProcess(self)
        self.process.setProcessChannelMode(QProcess.MergedChannels)
        self.process.readyReadStandardOutput.connect(self.read_output)
        self.process.finished.connect(self.finished)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.run_button = QPushButton("اجرای ممیزی فقط‌خواندنی ویندوز")
        self.save_button = QPushButton("ذخیره گزارش JSON")
        self.save_button.setEnabled(False)
        self.run_button.clicked.connect(self.run_audit)
        self.save_button.clicked.connect(self.save_report)

        row = QHBoxLayout()
        row.addWidget(self.run_button)
        row.addWidget(self.save_button)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(
            "ممیزی محلی و فقط‌خواندنی: وضعیت Microsoft Defender، فایروال، "
            "سرویس‌های امنیتی و BitLocker. هیچ تنظیمی تغییر نمی‌کند."
        ))
        layout.addLayout(row)
        layout.addWidget(self.output, 1)
        self.raw_json = ""

    def run_audit(self):
        if self.process.state() != QProcess.NotRunning:
            return
        powershell = shutil.which("powershell.exe") or shutil.which("pwsh.exe")
        if not powershell:
            QMessageBox.warning(self, "PowerShell پیدا نشد", "برای این ممیزی به PowerShell نیاز است.")
            return
        self.output.clear()
        self.output.setPlainText("در حال جمع‌آوری اطلاعات فقط‌خواندنی از همین رایانه...")
        self.raw_json = ""
        self.run_button.setEnabled(False)
        self.save_button.setEnabled(False)
        self.process.start(powershell, [
            "-NoLogo", "-NoProfile", "-NonInteractive",
            "-Command", POWERSHELL_AUDIT
        ])

    def read_output(self):
        self.raw_json += bytes(self.process.readAllStandardOutput()).decode("utf-8", errors="replace")

    def finished(self, exit_code, *_):
        self.run_button.setEnabled(True)
        if exit_code != 0:
            self.output.setPlainText(self.raw_json or "ممیزی با خطا پایان یافت.")
            return
        try:
            data = json.loads(self.raw_json.strip())
            self.raw_json = json.dumps(data, ensure_ascii=False, indent=2)
            self.output.setPlainText(self.raw_json)
            self.save_button.setEnabled(True)
        except (json.JSONDecodeError, TypeError):
            self.output.setPlainText(
                "خروجی قابل‌خواندن JSON دریافت نشد. ممکن است نسخه ویندوز یا دسترسی‌ها "
                "برخی فرمان‌ها را پشتیبانی نکنند.\n\n" + self.raw_json
            )

    def save_report(self):
        if not self.raw_json:
            return
        path, _ = QFileDialog.getSaveFileName(
            self, "ذخیره گزارش ممیزی", "windows-security-audit.json", "JSON (*.json)"
        )
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(self.raw_json)
            QMessageBox.information(self, "گزارش ذخیره شد", f"گزارش ذخیره شد:\n{path}")
        except OSError as exc:
            QMessageBox.critical(self, "خطای ذخیره", str(exc))

    def closeEvent(self, event):
        if self.process.state() != QProcess.NotRunning:
            self.process.terminate()
            if not self.process.waitForFinished(1500):
                self.process.kill()
        super().closeEvent(event)
