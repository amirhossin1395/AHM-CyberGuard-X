# © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — documented, authorized diagnostics only.
"""Catalog of vetted, local-only diagnostic profiles for Nmap and TShark.

Nmap profiles are intentionally pinned to 127.0.0.1. TShark profiles only
read a capture file explicitly selected by the user. This catalog excludes
exploit scripts, brute force, evasion, spoofing, and remote-target scanning.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class CommandProfile:
    tool: str
    category: str
    name: str
    description: str
    args: tuple[str, ...]


PROFILES = [
    CommandProfile("Nmap", "شناسایی محلی", "میزبان روشن است",
                   "بررسی پاسخ‌گویی localhost", ("-sn", "127.0.0.1")),
    CommandProfile("Nmap", "پورت‌های محلی", "۲۰ پورت متداول",
                   "بررسی TCP connect روی ۲۰ پورت متداول همین دستگاه",
                   ("-sT", "--top-ports", "20", "127.0.0.1")),
    CommandProfile("Nmap", "پورت‌های محلی", "پورت‌های ۱ تا ۱۰۰",
                   "بررسی محدوده کوچک پورت روی localhost",
                   ("-sT", "-p", "1-100", "127.0.0.1")),
    CommandProfile("Nmap", "تشخیص سرویس", "نسخه سرویس‌های محلی",
                   "تشخیص سبک نسخه سرویس‌های localhost",
                   ("-sV", "--version-light", "127.0.0.1")),
    CommandProfile("Nmap", "گزارش", "گزارش متنی",
                   "ذخیره گزارش متنی بررسی localhost",
                   ("-sT", "--top-ports", "20", "-oN", "nmap-local.txt", "127.0.0.1")),
    CommandProfile("Nmap", "گزارش", "گزارش XML",
                   "ذخیره گزارش XML بررسی localhost",
                   ("-sT", "--top-ports", "20", "-oX", "nmap-local.xml", "127.0.0.1")),
]

# Bounded, useful variants built from documented options, not invented commands.
for timing, timing_label in (("T2", "آرام"), ("T3", "معمولی")):
    for count, count_label in (("10", "۱۰"), ("20", "۲۰"), ("50", "۵۰")):
        PROFILES.append(CommandProfile(
            "Nmap", "پورت‌های محلی",
            f"{count_label} پورت، زمان‌بندی {timing_label}",
            "پروفایل محدود TCP connect فقط برای localhost",
            ("-sT", "--top-ports", count, f"-{timing}", "127.0.0.1"),
        ))

PROFILES.extend([
    CommandProfile("TShark", "تحلیل فایل", "خلاصه سلسله‌مراتب پروتکل‌ها",
                   "تحلیل آماری فایل PCAP/PCAPNG انتخاب‌شده",
                   ("-r", "{capture}", "-q", "-z", "io,phs")),
    CommandProfile("TShark", "تحلیل فایل", "فهرست ۱۰۰ بسته نخست",
                   "نمایش زمان، مبدأ، مقصد و پروتکل از فایل انتخاب‌شده",
                   ("-r", "{capture}", "-c", "100", "-T", "fields",
                    "-e", "frame.number", "-e", "frame.time",
                    "-e", "ip.src", "-e", "ip.dst", "-e", "_ws.col.Protocol")),
    CommandProfile("TShark", "تحلیل فایل", "آمار مکالمات TCP",
                   "نمایش آمار مکالمات TCP در فایل انتخاب‌شده",
                   ("-r", "{capture}", "-q", "-z", "conv,tcp")),
])


def search_profiles(query: str = ""):
    query = query.strip().casefold()
    if not query:
        return list(PROFILES)
    return [
        item for item in PROFILES
        if query in item.name.casefold()
        or query in item.category.casefold()
        or query in item.description.casefold()
        or query in item.tool.casefold()
    ]


def nmap_help():
    """Return help text from the installed Nmap binary, without running a scan."""
    import shutil
    import subprocess
    from pathlib import Path

    exe = shutil.which("nmap")
    if not exe:
        for candidate in (
            r"C:\Program Files (x86)\Nmap\nmap.exe",
            r"C:\Program Files\Nmap\nmap.exe",
        ):
            if Path(candidate).is_file():
                exe = candidate
                break
    if not exe:
        return "Nmap نصب نیست یا در PATH پیدا نشد."
    try:
        result = subprocess.run([exe, "--help"], capture_output=True,
                                text=True, timeout=8, errors="replace")
        return result.stdout or result.stderr or "راهنمای Nmap خروجی نداشت."
    except Exception as exc:
        return f"خواندن راهنمای Nmap ناموفق بود: {exc}"
