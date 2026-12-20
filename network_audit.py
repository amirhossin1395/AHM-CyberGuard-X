# © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — passive local network audit.
"""Collect local network-interface and socket metadata without sending probes."""

import json
import socket
from datetime import datetime, timezone
from pathlib import Path

import psutil
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QPlainTextEdit, QFileDialog, QMessageBox
)


def _address_data(address):
    return {
        "address": address.address,
        "netmask": address.netmask,
        "broadcast": address.broadcast,
        "ptp": address.ptp,
    }


def collect_network_snapshot():
    """Return passive metadata from this computer; no packets are transmitted."""
    interfaces = []
    stats = psutil.net_if_stats()
    for name, addresses in sorted(psutil.net_if_addrs().items()):
        entries = []
        for address in addresses:
            if address.family == socket.AF_INET:
                family = "IPv4"
            elif address.family == socket.AF_INET6:
                family = "IPv6"
            elif getattr(psutil, "AF_LINK", object()) == address.family:
                family = "MAC"
            else:
                family = str(address.family)
            entries.append({"family": family, **_address_data(address)})
        stat = stats.get(name)
        interfaces.append({
            "name": name,
            "is_up": bool(stat.isup) if stat else None,
            "duplex": str(stat.duplex) if stat else None,
            "speed_mbps": stat.speed if stat else None,
            "mtu": stat.mtu if stat else None,
            "addresses": entries,
        })

    connections = []
    notes = []
    try:
        for item in psutil.net_connections(kind="inet")[:500]:
            def endpoint(value):
                if not value:
                    return None
                return {"ip": value.ip, "port": value.port}
            connections.append({
                "protocol": "TCP" if item.type == socket.SOCK_STREAM else "UDP",
                "status": item.status,
                "local": endpoint(item.laddr),
                "remote": endpoint(item.raddr),
            })
    except (psutil.AccessDenied, OSError) as exc:
        notes.append(f"Socket details unavailable: {exc}")

    counters = {}
    try:
        for name, value in psutil.net_io_counters(pernic=True).items():
            counters[name] = {
                "bytes_sent": value.bytes_sent,
                "bytes_received": value.bytes_recv,
                "packets_sent": value.packets_sent,
                "packets_received": value.packets_recv,
                "errors_in": value.errin,
                "errors_out": value.errout,
                "drops_in": value.dropin,
                "drops_out": value.dropout,
            }
    except (psutil.Error, OSError) as exc:
        notes.append(f"Interface counters unavailable: {exc}")

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "computer": socket.gethostname(),
        "scope": "passive local metadata only; no network probes or remote scans",
        "interfaces": interfaces,
        "connections": connections,
        "io_counters": counters,
        "notes": notes,
    }


class NetworkAuditTab(QWidget):
    """Display and export a passive snapshot of this computer's network state."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.report = None
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        run = QPushButton("جمع‌آوری اطلاعات شبکه محلی")
        save_json = QPushButton("ذخیره JSON")
        save_csv = QPushButton("ذخیره CSV اتصالات")
        run.clicked.connect(self.refresh)
        save_json.clicked.connect(self.export_json)
        save_csv.clicked.connect(self.export_csv)

        buttons = QHBoxLayout()
        buttons.addWidget(run)
        buttons.addWidget(save_json)
        buttons.addWidget(save_csv)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(
            "ممیزی غیرفعال شبکه: رابط‌ها، IPها، وضعیت اتصال، شمارنده ترافیک و سوکت‌های محلی. "
            "هیچ بسته‌ای به شبکه ارسال و هیچ میزبان راه‌دوری اسکن نمی‌شود."
        ))
        layout.addLayout(buttons)
        layout.addWidget(self.output, 1)

    def refresh(self):
        try:
            self.report = collect_network_snapshot()
            self.output.setPlainText(json.dumps(self.report, ensure_ascii=False, indent=2))
        except Exception as exc:
            QMessageBox.critical(self, "خطای ممیزی شبکه", str(exc))

    def export_json(self):
        if not self.report:
            QMessageBox.information(self, "گزارشی موجود نیست", "ابتدا اطلاعات شبکه را جمع‌آوری کن.")
            return
        path, _ = QFileDialog.getSaveFileName(
            self, "ذخیره گزارش شبکه", "network-audit.json", "JSON (*.json)"
        )
        if not path:
            return
        try:
            Path(path).write_text(
                json.dumps(self.report, ensure_ascii=False, indent=2), encoding="utf-8"
            )
        except OSError as exc:
            QMessageBox.critical(self, "خطای ذخیره", str(exc))

    def export_csv(self):
        if not self.report:
            QMessageBox.information(self, "گزارشی موجود نیست", "ابتدا اطلاعات شبکه را جمع‌آوری کن.")
            return
        import csv
        path, _ = QFileDialog.getSaveFileName(
            self, "ذخیره اتصالات", "network-connections.csv", "CSV (*.csv)"
        )
        if not path:
            return
        try:
            with open(path, "w", newline="", encoding="utf-8-sig") as handle:
                writer = csv.DictWriter(
                    handle, fieldnames=["protocol", "status", "local_ip", "local_port",
                                        "remote_ip", "remote_port"]
                )
                writer.writeheader()
                for item in self.report["connections"]:
                    local = item["local"] or {}
                    remote = item["remote"] or {}
                    writer.writerow({
                        "protocol": item["protocol"], "status": item["status"],
                        "local_ip": local.get("ip", ""), "local_port": local.get("port", ""),
                        "remote_ip": remote.get("ip", ""), "remote_port": remote.get("port", ""),
                    })
        except OSError as exc:
            QMessageBox.critical(self, "خطای ذخیره", str(exc))
