# Copyright © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — legal and defensive use only.
"""Optional ctypes bridge to the compiled C++ engine."""

import ctypes
import os
import sys
from pathlib import Path


def _candidate_libraries():
    root = Path(__file__).resolve().parent
    packaged_root = Path(getattr(sys, "_MEIPASS", root))
    if os.name == "nt":
        names = ("AhmNative.dll",)
    elif sys.platform == "darwin":
        names = ("libAhmNative.dylib",)
    else:
        names = ("libAhmNative.so",)
    for base in (packaged_root, root / "native" / "build" / "bin"):
        for name in names:
            yield base / name


class NativeEngine:
    def __init__(self):
        self.library_path = next((p for p in _candidate_libraries() if p.is_file()), None)
        self.library = None
        self.error = None
        if self.library_path is None:
            self.error = "کتابخانه بومی ساخته نشده است."
            return
        try:
            self.library = ctypes.CDLL(str(self.library_path))
            self.library.ahm_native_engine_version.restype = ctypes.c_char_p
            self.library.ahm_native_os_name.restype = ctypes.c_char_p
            self.library.ahm_native_architecture.restype = ctypes.c_char_p
            self.library.ahm_native_logical_cpu_count.restype = ctypes.c_uint32
            self.library.ahm_native_pointer_bits.restype = ctypes.c_uint32
        except (OSError, AttributeError) as exc:
            self.library = None
            self.error = str(exc)

    @staticmethod
    def _decode(value):
        return value.decode("utf-8", errors="replace") if value else "نامشخص"

    def get_info(self):
        if self.library is None:
            return {"available": False, "error": self.error}
        return {
            "available": True,
            "version": self._decode(self.library.ahm_native_engine_version()),
            "os": self._decode(self.library.ahm_native_os_name()),
            "architecture": self._decode(self.library.ahm_native_architecture()),
            "logical_cpus": int(self.library.ahm_native_logical_cpu_count()),
            "pointer_bits": int(self.library.ahm_native_pointer_bits()),
            "library_path": str(self.library_path),
        }
