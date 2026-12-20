"""Catalog of safe, local-only diagnostic command profiles for Nmap and TShark.

This module deliberately does not expose arbitrary NSE scripts, exploit checks,
evasion flags, spoofing, brute force, or remote-target scanning.
"""
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class CommandProfile:
    tool: str
    category: str
    name: str
    description: str
    args: tuple[str, ...]


NMAP_BASE = [
    CommandProfile("Nmap", "شناسایی محلی", "میزبان روشن است", "بررسی پاسخ‌گویی localhost", ("-sn", "127.0.0.1")),
    CommandProfile("Nmap", "پورت‌های محلی", "پورت‌های پیش‌فرض", "بررسی پورت‌های متداول فقط روی همین دستگاه", ("-sT", "--top-ports", "20", "127.0.0.1")),
    CommandProfile("Nmap", "پورت‌های محلی", "محدوده کوچک پورت", "بررسی پورت‌های ۱ تا ۱۰۰ روی همین دستگاه", ("-sT", "-p", "1-100", "127.0.0.1")),
    CommandProfile("Nmap", "تشخیص سرویس", "نسخه سرویس‌های محلی", "تشخیص نسخه سرویس‌های در دسترس روی localhost", ("-sV", "--version-light", "127.0.0.1")),
    CommandProfile("Nmap", "گزارش", "خروجی عادی", "گزارش خوانا از بررسی localhost", ("-sT", "--top-ports", "20", "-oN", "nmap-local.txt", "127.0.0.1")),
    CommandProfile("Nmap", "گزارش", "خروجی XML", "گزارش XML برای پردازش بعدی", ("-sT", "--top-ports", "20", "-oX", "nmap-local.xml", "127.0.0.1")),
]

# Generate useful, bounded combinations without inventing unsupported flags.
for timing, timing_label in (("T2", "آرام"), ("T3", "معمولی")):
    for count, count_label in ((("10"), "۱۰ پورت"), (("20"), "۲۰ پورت"), (("50"), "۵۰ پورت")):
        NMAP_BASE.append(CommandProfile(
            "Nmap", "پورت‌های محلی", f"اسکن {count_label}، سرعت {timing_label}",
            "پروفایل محدود برای localhost",
            ("-sT", "--top-ports", count, "-" + timing, "127.0.0.1")
        ))

TSHARK_BASE = [
    CommandProfile("TShark", "تحلیل فایل", "خلاصه فایل ضبط", "نمایش خلاصه فایل PCAP/PCAPNG انتخاب‌شده", ("-r", "{capture}", "-q", "-z", "io,phs")),
    CommandProfile("TShark", "تحلیل فایل", "فهرست بسته‌ها", "نمایش شماره، زمان، مبدأ، مقصد و پروتکل", ("-r", "{capture}", "-c", "100", "-T", "fields", "-e", "frame.number", "-e", "frame.time", "-e", "ip.src", "-e", "ip.dst", "-e", "_ws.col.Protocol")),
    CommandProfile("TShark", "تحلیل فایل", "آمار پروتکل‌ها", "آمار سلسله‌مراتب پروتکل‌ها در فایل انتخاب‌شده", ("-r", "{capture}", "-q", "-z", "io,phs")),
]

PROFILES = NMAP_BASE + TSHARK_BASE


def search_profiles(query: str = ""):
    query = query.strip().casefold()
    if not query:
        return PROFILES
    return [
        item for item in PROFILES
        if query in item.name.casefold()
        or query in item.category.casefold()
        or query in item.description.casefold()
        or query in item.tool.casefold()
    ]


def nmap_help():
    import shutil
    import subprocess
    from pathlib import Path

    exe = shutil.which("nmap")
    if not exe:
        for candidate in (
            r"C:\\Program Files (x86)\\Nmap\\nmap.exe",
            r"C:\\Program Files\\Nmap\\nmap.exe",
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
