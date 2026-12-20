# Copyright © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — optional, user-initiated model download.
"""Download a pinned GGUF model and verify its SHA-256 before use."""

import hashlib
import os
import urllib.request
from pathlib import Path

from PySide6.QtCore import QThread, Signal


class ModelDownloadWorker(QThread):
    progress = Signal(int)
    status = Signal(str)
    completed = Signal(bool, str, str)

    def __init__(self, url, destination, expected_sha256, parent=None):
        super().__init__(parent)
        self.url = url
        self.destination = Path(destination)
        self.expected_sha256 = expected_sha256.lower()
        self._cancel_requested = False

    def cancel(self):
        self._cancel_requested = True

    def run(self):
        partial = self.destination.with_name(self.destination.name + ".part")
        try:
            if self.destination.exists():
                self.destination.unlink()
            self.destination.parent.mkdir(parents=True, exist_ok=True)
            request = urllib.request.Request(
                self.url,
                headers={"User-Agent": "AHM-CyberGuard-X/1.0"},
            )
            digest = hashlib.sha256()
            with urllib.request.urlopen(request, timeout=30) as response:
                total = int(response.headers.get("Content-Length", "0") or 0)
                downloaded = 0
                with partial.open("wb") as output:
                    while True:
                        if self._cancel_requested:
                            raise InterruptedError("دانلود به درخواست کاربر لغو شد.")
                        chunk = response.read(1024 * 1024)
                        if not chunk:
                            break
                        output.write(chunk)
                        digest.update(chunk)
                        downloaded += len(chunk)
                        if total > 0:
                            self.progress.emit(min(99, int(downloaded * 100 / total)))
            actual = digest.hexdigest()
            if actual.lower() != self.expected_sha256:
                raise ValueError(
                    "بررسی SHA-256 ناموفق بود؛ فایل دانلودشده قابل استفاده نیست."
                )
            os.replace(partial, self.destination)
            self.progress.emit(100)
            self.completed.emit(True, "مدل دانلود و صحت SHA-256 آن تأیید شد.", str(self.destination))
        except InterruptedError as exc:
            try:
                partial.unlink(missing_ok=True)
            except OSError:
                pass
            self.completed.emit(False, str(exc), "")
        except Exception as exc:
            try:
                partial.unlink(missing_ok=True)
            except OSError:
                pass
            self.completed.emit(False, f"دانلود ناموفق بود: {exc}", "")
