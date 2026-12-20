# Copyright © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — optional, user-initiated model downloads.
"""Download one- or multi-part GGUF models and validate each part."""

import hashlib
import os
import urllib.request
from pathlib import Path

from PySide6.QtCore import QThread, Signal


class ModelDownloadWorker(QThread):
    progress = Signal(int)
    status = Signal(str)
    completed = Signal(bool, str, str)

    def __init__(self, files, destination_dir, parent=None):
        super().__init__(parent)
        self.files = files
        self.destination_dir = Path(destination_dir)
        self._cancel_requested = False

    def cancel(self):
        self._cancel_requested = True

    def run(self):
        partials = []
        try:
            self.destination_dir.mkdir(parents=True, exist_ok=True)
            total_size = sum(int(item.get("size") or 0) for item in self.files)
            total_done = 0
            hashes = []

            for index, item in enumerate(self.files):
                target = self.destination_dir / item["name"]
                partial = target.with_name(target.name + ".part")
                partials.append(partial)
                digest = hashlib.sha256()
                downloaded = 0
                request = urllib.request.Request(
                    item["url"],
                    headers={"User-Agent": "AHM-CyberGuard-X/1.0"},
                )
                with urllib.request.urlopen(request, timeout=30) as response:
                    response_length = response.headers.get("Content-Length")
                    current_total = int(item.get("size") or response_length or 0)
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
                            done = total_done + downloaded
                            denominator = total_size or current_total
                            if denominator > 0:
                                self.progress.emit(min(99, int(done * 100 / denominator)))

                expected_size = int(item.get("size") or 0)
                if expected_size and downloaded != expected_size:
                    raise ValueError(
                        f"اندازه {item['name']} معتبر نیست: {downloaded:,} بایت دریافت شد."
                    )
                if current_total and downloaded != current_total:
                    raise ValueError(
                        f"دانلود {item['name']} ناقص است: {downloaded:,} از {current_total:,} بایت."
                    )
                with partial.open("rb") as model_file:
                    if model_file.read(4) != b"GGUF":
                        raise ValueError(f"فایل {item['name']} سربرگ GGUF معتبر ندارد.")
                hashes.append(f"{item['name']}: {digest.hexdigest()}")
                total_done += downloaded

            if self._cancel_requested:
                raise InterruptedError("دانلود به درخواست کاربر لغو شد.")

            targets = []
            for item, partial in zip(self.files, partials):
                target = self.destination_dir / item["name"]
                os.replace(partial, target)
                targets.append(target)

            self.progress.emit(100)
            message = (
                "دانلود کامل شد؛ اندازه و سربرگ GGUF تمام فایل‌ها بررسی شدند.\n"
                + "\n".join(hashes)
                + "\nهش‌ها محاسبه شده‌اند و به‌معنای تأیید ناشر نیستند."
            )
            self.completed.emit(True, message, str(targets[0]))
        except InterruptedError as exc:
            for partial in partials:
                try:
                    partial.unlink(missing_ok=True)
                except OSError:
                    pass
            self.completed.emit(False, str(exc), "")
        except Exception as exc:
            for partial in partials:
                try:
                    partial.unlink(missing_ok=True)
                except OSError:
                    pass
            self.completed.emit(False, f"دانلود ناموفق بود: {exc}", "")
