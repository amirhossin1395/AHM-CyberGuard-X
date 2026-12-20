# Copyright © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — optional, user-initiated model download.
"""Download a pinned GGUF model, validate its size/header and calculate SHA-256."""

import hashlib
import os
import re
import urllib.request
from pathlib import Path

from PySide6.QtCore import QThread, Signal


class ModelDownloadWorker(QThread):
    progress = Signal(int)
    status = Signal(str)
    completed = Signal(bool, str, str)

    def __init__(self, url, destination, expected_size, parent=None):
        super().__init__(parent)
        self.url = url
        self.destination = Path(destination)
        self.expected_size = int(expected_size)
        self._cancel_requested = False

    def cancel(self):
        self._cancel_requested = True

    def run(self):
        partial = self.destination.with_name(self.destination.name + ".part")
        try:
            self.destination.parent.mkdir(parents=True, exist_ok=True)
            request = urllib.request.Request(
                self.url,
                headers={"User-Agent": "AHM-CyberGuard-X/1.0"},
            )
            digest = hashlib.sha256()
            with urllib.request.urlopen(request, timeout=30) as response:
                total_header = response.headers.get("Content-Length")
                total = int(total_header) if total_header and total_header.isdigit() else self.expected_size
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

            if downloaded != self.expected_size:
                raise ValueError(
                    f"اندازه فایل معتبر نیست: {downloaded:,} بایت دریافت شد؛ "
                    f"{self.expected_size:,} بایت انتظار می‌رفت."
                )
            with partial.open("rb") as model_file:
                if model_file.read(4) != b"GGUF":
                    raise ValueError("فایل دریافتی ساختار GGUF معتبر ندارد.")

            sha256 = digest.hexdigest()
            os.replace(partial, self.destination)
            self.progress.emit(100)
            message = (
                "دانلود کامل شد. اندازه و سربرگ GGUF بررسی شدند.\n"
                f"SHA-256 محاسبه‌شده: {sha256}\n"
                "این هش برای ثبت و مقایسه بعدی است؛ به‌دلیل نبود هش مرجع مستقل، "
                "تطبیق رمزنگاری‌شده با ناشر ادعا نمی‌شود."
            )
            self.completed.emit(True, message, str(self.destination))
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
