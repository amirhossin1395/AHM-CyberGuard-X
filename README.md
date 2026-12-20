# AHM CyberGuard X™ ©
### Multilingual Cybersecurity Workbench | میزکار چندزبانه امنیت سایبری

**© 2026 AmirHosseinHajiMoradkhani. AHM CyberGuard X™ is the project name and claimed mark.**

[فارسی](#فارسی) · [English](#english) · [中文](#中文) · [Русский](#русский) · [العربية](#العربية)

> **For legal and ethical use only.** Use this software only on devices, networks, and IP addresses that you own or are explicitly authorized to assess. A public IP address is not automatically an authorized target.

---

## Project at a glance

AHM CyberGuard X™ is an evolving cross-platform Windows and Linux desktop cybersecurity workbench. Its goal is to bring together trustworthy local diagnostics, selected security-tool integrations, packet-capture analysis, file inspection, and clear reports in one multilingual application.

This repository is an active development project, not a finished commercial security suite. The README distinguishes implemented functionality from planned work so users can make informed decisions.

### Supported languages

- فارسی (Persian, RTL)
- English (LTR)
- 简体中文 (Simplified Chinese)
- Русский (Russian)
- العربية (Arabic, RTL)

The documentation is provided in all five languages below. Full application-wide localization is an ongoing engineering task; a translated README does not mean every screen has already been translated.

### Current implementation

The following capabilities are present in the current source tree:

- PySide6 desktop application with a right-to-left Persian layout.
- Optional C++17 native engine connected to Python through a small C-compatible ABI and `ctypes`; its first read-only module reports native platform, architecture, pointer width, and logical CPU count.
- An offline AI assistant integration using a local `llama.cpp` executable and a user-provided GGUF model; no remote API key or cloud inference is used by this module.
- Real PowerShell/CMD/Python terminals on Windows and Bash/Zsh/Python terminals on Linux.
- Local system information, process listing, and network-connection inspection through psutil.
- SHA-256 hashing of a user-selected file, without executing that file.
- Detection of locally installed Nmap and TShark binaries through PATH and common Windows installation paths.
- Read-only local Windows and Linux security posture audits for Microsoft Defender, Windows Firewall profiles, selected security services, and BitLocker status, with JSON report export.
- Read-only Android device inventory over USB ADB and Android wireless debugging, including device/build properties, security-patch level, encryption properties, third-party package list, and JSON report export. Android Platform Tools must be installed separately; wireless pairing requires the user's confirmation on the phone.
- Passive local network audit of this computer's interfaces, IPv4/IPv6/MAC addresses, link state, traffic counters, and local socket metadata, with JSON and CSV exports. It sends no probes and does not scan remote hosts.
- Nmap diagnostic profiles currently restricted to 127.0.0.1.
- TShark analysis of a capture file explicitly selected by the user.
- Searchable profiles and retrieval of the installed Nmap help output.
- GitHub Actions workflows for Windows executables and Kali-compatible Linux binaries with PyInstaller.
- Unit tests that check important safety properties of the command catalog.

### Not yet represented as completed

The following are planned and must not be assumed to exist until implemented and tested:

- Complete translations of every screen and dialog in all five languages.
- A customer authorization and scope-management workflow for third-party assessments.
- A comprehensive report engine with signed evidence, JSON, CSV, and PDF exports.
- Expanded Windows security auditing beyond the initial read-only Defender, firewall, service, and BitLocker snapshot.
- Additional native C and C++ modules for performance-sensitive, defensive local analysis.
- A large, provenance-tracked command reference covering additional tools.
- Installer signing, release automation, and verified Windows 10/11 compatibility testing.
- Cloud accounts, multi-user roles, remote orchestration, or a hosted backend.

---

## Legal and ethical use policy

AHM CyberGuard X™ is intended for lawful administration, defensive security, education, and authorized assessment.

1. Only assess systems that you own or for which you have explicit, current permission.
2. Permission must cover the exact IP addresses, domains, time window, methods, and intensity of the test.
3. Do not treat an address being publicly reachable as permission to scan it.
4. Do not scan random public IP addresses, broad Internet ranges, or third-party infrastructure without authorization.
5. Respect service terms, local law, privacy requirements, and the system owner's rules.
6. Stop immediately if an assessment causes instability, unexpected load, or disruption.
7. Protect captured traffic and reports. They may contain personal data, tokens, internal addresses, or other sensitive information.
8. Keep evidence only as long as needed and share it only with authorized recipients.

The current Nmap launcher is intentionally limited to localhost. A future authorized-target feature must include explicit scope entry, ownership/permission confirmation, conservative rate limits, audit logs, and a clear stop control. A checkbox alone is not proof of authorization.

This project does not provide features for credential theft, malware deployment, destructive activity, stealth, security-control bypass, brute force, or automated exploitation.

## Command catalogue: provenance over volume

The project does not invent command names or promise an arbitrary number such as 5,313. A useful catalogue must be traceable to real software and documentation.

Command-reference work follows these rules:

- Prefer the official manual and help output for the exact installed tool version.
- Record the source URL, tool name, version, retrieval date, and relevant manual section.
- Keep source text and command examples within the source's license and quotation rules; summarize rather than copy large passages.
- Parse local help output where practical, then review and classify entries before making them runnable.
- Separate informational options, defensive diagnostics, file analysis, and actions that can affect remote systems.
- Never automatically expose every documented option as a one-click action.
- Keep potentially disruptive, intrusive, evasion-oriented, credential-related, or exploit-oriented features out of the runnable catalogue.
- Test each runnable profile and pin its allowed target scope.

The official documentation is the source of truth for supported options. A tool's documentation may describe powerful capabilities that are intentionally not exposed by this application.

### Primary technical references

- Nmap Reference Guide: https://nmap.org/book/man.html
- Nmap official documentation index: https://nmap.org/docs.html
- Wireshark / TShark manual: https://www.wireshark.org/docs/man-pages/tshark.html
- Python 3.13 library reference: https://docs.python.org/3.13/library/

The project is not affiliated with or endorsed by the Nmap Project, Wireshark Foundation, Python Software Foundation, or Microsoft.

## Offline AI assistant

The **AHM Cyber AI™** module has two local modes: **Chat** for general questions, learning, and programming help, and **Security Analysis** for defensive analysis of supplied reports, logs, packet-capture summaries, and configuration text. It runs locally through `llama.cpp` and a GGUF instruction model. It does not call a hosted AI API or upload prompts. Chat history is kept in memory for the current app session only. Model download is optional and starts only when the user presses the download button. The optional model catalog currently offers Qwen2.5 1.5B Q4_K_M (about 1.12 GB, the lightest choice), Qwen2.5 3B Q4_K_M (about 2.10 GB), and Qwen2.5 7B Q4_K_M (about 4.68 GB across two GGUF shards). Practical minimum system guidance: 1.5B: 6 GB RAM; 3B: 8 GB RAM; 7B: 16 GB RAM. These are estimates, not guarantees, and context length plus other running applications affect memory use. Use Windows 10/11 64-bit and an x64 CPU; AVX2 support is recommended for llama.cpp performance. Keep at least the model file size plus 2 GB of free disk space for temporary files. The app checks each downloaded file's expected size and GGUF header, then calculates SHA-256 values for reference. Since the repository metadata does not provide independently verified SHA-256 checksums, the app does not claim publisher-authenticated checksum verification. Model weights are not bundled in the repository or EXE.

1. Obtain a trusted Windows build of `llama.cpp` and locate `llama-cli.exe`.
2. Either select an existing local GGUF model or explicitly start the optional model download in the app.
3. Select `llama-cli.exe` and the local `.gguf` file.
4. Supply a report, log excerpt, packet-capture summary, or configuration text from a system you own or are authorized to assess. The AI analyzes only supplied text; it does not run scans or execute its suggestions.

The optional catalog now includes six choices: Qwen2.5 1.5B Q4_K_M (about 1.12 GB, 6 GB RAM+), BlueTeam 1.5B Q4_K_M (about 986 MB, 6 GB RAM+; experimental and English-focused), Qwen2.5 3B Q4_K_M (about 2.10 GB, 8 GB RAM+), CyberSec Assistant 3B Q4_K_M (about 1.93 GB, 8 GB RAM+; its model card lists English and French), CyberGPT 4B Q4_K_M (about 2.5 GB, 8–12 GB RAM+), and Qwen2.5 7B Q4_K_M (about 4.68 GB across two shards, 16 GB RAM+). The specialist models are presented for defensive learning and analysis only. BlueTeam is explicitly experimental and may hallucinate identifiers or rule details; verify all outputs. The CyberSec Assistant and CyberGPT are community fine-tunes, not official Qwen releases. Model RAM figures are practical estimates, not guarantees. The inference module itself has no network client. The separate optional downloader contacts the configured Hugging Face model URL only after an explicit user action. Its safety instructions are guidance, not a security boundary; do not treat model output as verified facts. Smaller quantized models use less RAM but may be less capable. The model's language quality, context length, and speed depend on the selected model and hardware.

## Offline operation

Core analysis is designed to work without a cloud account or runtime Internet connection: system inspection, file hashing, local Nmap profiles, analysis of locally stored packet captures, and local AI inference. Nmap, Wireshark/TShark, `llama.cpp`, and a GGUF model are separate local dependencies that must be installed or copied to the device beforehand. Updating tools, optionally downloading a model, reading online documentation, or checking for updates requires a connection and is not part of offline runtime.

## Requirements

- Windows 10 or Windows 11 (the current target platform; compatibility still needs broader testing).
- Python 3.13.
- Git for source checkout.
- Nmap installed separately for Nmap integration.
- Wireshark with TShark installed separately for packet-capture analysis.

The application should continue to start when optional external tools are absent; their integration panels should report that the tool was not found.

## Development setup

### Optional offline AI assistant

Install or build `llama.cpp` separately. Start the app and open **هوش مصنوعی آفلاین**. Select an existing GGUF model or press the optional download button to fetch the suggested Qwen2.5-1.5B-Instruct Q4_K_M model. Select `llama-cli.exe` as the local engine. The app stores selected paths in `config/local_ai.json`; this local configuration file is created on first save and is not committed. The example is in `config/local_ai.example.json`.

### Optional native C++ engine

To build the native component locally, install CMake and Visual Studio C++ Build Tools, then run:

```powershell
cmake -S native -B native/build -A x64
cmake --build native/build --config Release
python main.py
```

The GUI reports whether the native DLL was loaded. The application remains usable when the optional DLL is absent. See [native/README.md](native/README.md) for details.

Open PowerShell in the repository directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

Run the test suite:

```powershell
python -m unittest discover -s tests -v
```

If PowerShell blocks activation in your environment, use the Python executable inside the virtual environment directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

## Build the Windows executable

The GitHub Actions workflow named **Build Windows EXE** installs Python 3.13, installs project dependencies, runs the test suite, and packages the desktop application with PyInstaller.

To start a build manually:

1. Open the repository's **Actions** tab.
2. Select **Build Windows EXE**.
3. Choose **Run workflow**.
4. Wait for the workflow to finish.
5. Download the **AHM-CyberGuard-X-Windows** artifact only if the run succeeds.

A workflow file or a commit does not prove that an executable was built successfully. Check the actual run status and test the resulting artifact before distributing it.

## Repository map

```text
AHM-CyberGuard-X/
├── main.py
├── integrations.py
├── command_catalog.py
├── native_bridge.py
├── native_engine_tab.py
├── native/
│   ├── CMakeLists.txt
│   ├── README.md
│   └── src/ahm_native.cpp
├── requirements.txt
├── tests/
│   └── test_command_catalog.py
├── docs/
│   └── COMMAND_SOURCES.md
└── .github/
    └── workflows/
        └── build-windows.yml
```

## Quality and release principles

- No fake terminal output or simulated scan results.
- No claim that a tool is installed until its executable is located and queried.
- No claim that a build succeeded until GitHub Actions reports success.
- No command is called safe merely because it appears in a manual.
- No collection-size target takes priority over correctness, traceability, and safety.
- User-facing errors should explain what failed and how to diagnose it.
- Reports should state the tool version, timestamp, scope, and exact operation performed.
- Localization must preserve technical accuracy, not merely translate button labels.
- Dependencies should be minimized and updated deliberately.

## Roadmap

### Foundation
- [x] Real local subprocess terminals.
- [x] Local system and connection inspection.
- [x] SHA-256 file hashing.
- [x] Nmap and TShark detection.
- [x] Localhost-only Nmap profiles.
- [x] Selected-capture TShark analysis.
- [x] Initial automated safety tests.
- [x] Add an optional C++17 native engine with a C-compatible exported interface.
- [x] Add a local llama.cpp / GGUF AI assistant tab with no remote API integration.
- [x] Add read-only Android inventory over USB and Android wireless debugging ADB.
- [x] Connect the native engine to the Python GUI and bundle its DLL in the Windows build workflow.
- [ ] Verify runtime behavior on clean Windows 10 and Windows 11 installations.
- [ ] Add robust process lifecycle handling and graceful shutdown.

### Analysis and reporting
- [ ] Structured Nmap XML import and parsing.
- [ ] PCAP/PCAPNG protocol, DNS, TCP conversation, and TLS-metadata summaries.
- [ ] JSON and CSV reports with reproducible metadata.
- [ ] Optional PDF report export.
- [ ] File metadata and file-type inspection without executing files.
- [ ] Report redaction controls for sensitive information.

### Authorization and multi-user readiness
- [ ] Explicit assessment-scope records.
- [ ] Permission evidence and expiry fields.
- [ ] Per-user roles and audit history.
- [ ] Conservative rate and concurrency controls.
- [ ] Stop button and cancellation propagation.
- [ ] No arbitrary public-IP scanning mode.

### Localization and accessibility
- [ ] Central translation catalogue for Persian, English, Simplified Chinese, Russian, and Arabic.
- [ ] Runtime language selector.
- [ ] Correct RTL/LTR switching and layout verification.
- [ ] Localized errors, reports, dates, and number formatting.
- [ ] Keyboard navigation and readable contrast.

### Distribution
- [ ] Versioned releases.
- [ ] Dependency and license inventory.
- [ ] Reproducible build checks.
- [ ] Code-signing evaluation.
- [ ] Windows installer and upgrade/uninstall tests.

## Copyright and trademark notice

Copyright © 2026 AmirHosseinHajiMoradkhani. The software is distributed under the MIT License in the repository's LICENSE file. The copyright notice and license terms must remain with copies or substantial portions of the software as required by that license.

**AHM CyberGuard X™** is used as the project's claimed mark. The ™ symbol does not mean that a trademark registration has been granted. Third-party names and logos belong to their respective owners. Nmap, Wireshark, TShark, Python, Windows, PowerShell, and CMD are referenced only to identify compatible tools and platforms.

---

# فارسی

## معرفی پروژه

**AHM CyberGuard X™ ©** یک میزکار چندزبانه امنیت سایبری برای ویندوز است که با هدف گردآوری ابزارهای واقعی بررسی سیستم، تحلیل شبکه، تحلیل فایل و گزارش‌گیری دفاعی توسعه داده می‌شود.

**این نرم‌افزار فقط برای استفاده قانونی و اخلاقی طراحی شده است.** استفاده از آن فقط روی دستگاه‌ها، شبکه‌ها و نشانی‌های IP مجاز است که مالک آن‌ها هستید یا اجازه صریح و معتبر برای ارزیابی آن‌ها دارید. عمومی بودن یک IP به معنی داشتن اجازه اسکن آن نیست.

این مخزن هنوز در حال توسعه است. این README میان قابلیت‌های موجود و برنامه‌های آینده تفاوت می‌گذارد تا هیچ قابلیت پیاده‌سازی‌نشده‌ای به‌عنوان محصول آماده معرفی نشود.

### هوش مصنوعی آفلاین

تب **AHM Cyber AI™** از موتور محلی `llama.cpp` و یک مدل زبانی GGUF که کاربر روی دستگاه دارد استفاده می‌کند. این بخش به API ابری وصل نمی‌شود و متن پرسش‌ها را آپلود نمی‌کند. فایل موتور و مدل باید از قبل تهیه و روی دستگاه قرار داده شوند؛ به دلیل حجم زیاد و مجوزهای جداگانه، داخل مخزن یا EXE قرار نمی‌گیرند. هوش مصنوعی برای تحلیل دفاعی گزارش‌ها و توضیح مفاهیم است و فرمان‌ها را اجرا نمی‌کند.

### کارکرد آفلاین

بررسی سیستم، هش فایل، پروفایل‌های محلی Nmap، تحلیل فایل‌های ضبط‌شده محلی با TShark و استنتاج هوش مصنوعی محلی برای کار بدون اینترنت طراحی شده‌اند. ابزارهای Nmap، Wireshark/TShark، موتور `llama.cpp` و مدل GGUF باید از قبل نصب یا به دستگاه منتقل شده باشند. دریافت به‌روزرسانی، مستندات آنلاین و دانلود مدل به اینترنت نیاز دارد.

### زبان‌ها

- فارسی، راست‌چین
- انگلیسی، چپ‌چین
- چینی ساده‌شده
- روسی
- عربی، راست‌چین

مستندات این مخزن به هر پنج زبان ارائه می‌شود. ترجمه README به معنی تکمیل ترجمه تمام صفحه‌ها و پنجره‌های برنامه نیست؛ یکپارچه‌سازی کامل زبان‌ها بخشی از نقشه راه است.

### قابلیت‌های پیاده‌سازی‌شده در کد فعلی

- برنامه دسکتاپ مبتنی بر PySide6 با چیدمان فارسی راست‌چین.
- ترمینال‌های واقعی PowerShell، CMD و Python در ویندوز با فرایندهای مستقل.
- نمایش اطلاعات سیستم، پردازش‌ها و اتصالات شبکه با psutil.
- محاسبه هش SHA-256 فایل انتخاب‌شده، بدون اجرای فایل.
- شناسایی فایل اجرایی Nmap و TShark از PATH و مسیرهای رایج ویندوز.
- پروفایل‌های محدود Nmap که در نسخه فعلی فقط 127.0.0.1 را هدف می‌گیرند.
- تحلیل فایل PCAP/PCAPNG که کاربر خودش انتخاب می‌کند، با TShark.
- جست‌وجو در پروفایل‌ها و نمایش راهنمای واقعی Nmap نصب‌شده.
- گردش‌کار GitHub Actions برای ساخت فایل اجرایی ویندوز با PyInstaller.
- آزمون‌های خودکار برای بررسی چند ویژگی مهم ایمنی کاتالوگ فرمان‌ها.

### مواردی که هنوز کامل نشده‌اند

موارد زیر تا زمان پیاده‌سازی و آزمون نباید قابلیت آماده تلقی شوند:

- ترجمه کامل تمام صفحه‌ها و پنجره‌ها به پنج زبان.
- مدیریت محدوده مجاز ارزیابی برای مشتریان و کاربران دیگر.
- گزارش‌ساز کامل با خروجی JSON، CSV و PDF.
- ماژول جامع ممیزی امنیتی ویندوز.
- مرجع بزرگ فرمان‌ها با منبع، نسخه و تاریخ مستندات.
- امضای نصب‌کننده و آزمون سازگاری کامل روی Windows 10 و 11.
- حساب ابری، نقش‌های چندکاربره، اجرای از راه دور یا سرور میزبانی‌شده.

## سیاست استفاده قانونی و اخلاقی

AHM CyberGuard X™ برای مدیریت قانونی سیستم، امنیت دفاعی، آموزش و ارزیابی دارای مجوز ساخته می‌شود.

1. فقط سیستم‌هایی را بررسی کنید که مالک آن‌ها هستید یا اجازه معتبر و صریح برای بررسی آن‌ها دارید.
2. مجوز باید IPها، دامنه‌ها، بازه زمانی، روش‌ها و شدت آزمون را مشخص کند.
3. در دسترس بودن یک IP عمومی به معنی مجاز بودن اسکن آن نیست.
4. IPهای تصادفی عمومی، محدوده‌های بزرگ اینترنت و زیرساخت اشخاص ثالث را بدون مجوز اسکن نکنید.
5. قوانین محل استفاده، حریم خصوصی، شرایط سرویس و دستورالعمل مالک سیستم را رعایت کنید.
6. اگر آزمون باعث اختلال، بار غیرمنتظره یا ناپایداری شد، آن را متوقف کنید.
7. فایل‌های ضبط شبکه و گزارش‌ها ممکن است حاوی داده شخصی، توکن، نشانی داخلی و اطلاعات حساس باشند. از آن‌ها محافظت کنید.
8. شواهد را فقط تا زمان نیاز نگه دارید و فقط با افراد مجاز به اشتراک بگذارید.

راه‌انداز فعلی Nmap عمداً به localhost محدود شده است. هر قابلیت آینده برای هدف‌های مجاز باید محدوده دقیق، ثبت مجوز، محدودیت نرخ محافظه‌کارانه، گزارش رویداد و دکمه توقف داشته باشد. زدن یک تیک به‌تنهایی اثبات مجوز نیست.

قابلیت سرقت اطلاعات، انتشار بدافزار، تخریب، پنهان‌کاری، دور زدن کنترل‌های امنیتی، حمله حدس رمز و بهره‌برداری خودکار در اهداف این پروژه نیست.

## کاتالوگ فرمان‌ها: منبع معتبر، نه عددسازی

نام فرمان یا تعداد دلخواهی مانند ۵۳۱۳ نباید ساخته شود. کاتالوگ معتبر باید به نرم‌افزار واقعی و مستندات آن قابل ردیابی باشد.

قواعد گردآوری مرجع فرمان‌ها:

- اولویت با راهنمای رسمی و خروجی راهنمای همان نسخه نصب‌شده ابزار است.
- برای هر مورد، نشانی منبع، نام ابزار، نسخه، تاریخ دریافت و بخش مستندات ثبت می‌شود.
- متن مستندات مطابق مجوز و محدودیت نقل‌قول منبع استفاده می‌شود؛ به‌جای کپی طولانی، خلاصه‌سازی انجام می‌شود.
- در صورت امکان خروجی راهنمای محلی استخراج و سپس هر مورد پیش از قابل‌اجرا شدن بازبینی و دسته‌بندی می‌شود.
- گزینه‌های اطلاعاتی، عیب‌یابی دفاعی، تحلیل فایل و عملیات اثرگذار بر سیستم‌های دیگر از هم جدا می‌شوند.
- همه گزینه‌های مستندشده به‌صورت خودکار به دکمه اجرایی تبدیل نمی‌شوند.
- قابلیت‌های مخرب، تهاجمی، پنهان‌کارانه، مرتبط با سرقت اعتبارنامه یا بهره‌برداری خودکار وارد کاتالوگ اجرایی نمی‌شوند.
- هر پروفایل اجرایی باید آزموده شود و محدوده هدف مجاز آن مشخص باشد.

مستندات رسمی مرجع نهایی گزینه‌های هر ابزار است؛ اما وجود یک گزینه در مستندات به معنی مناسب بودن آن برای اجرای یک‌کلیکی در این برنامه نیست.

### منابع فنی اصلی

- راهنمای مرجع Nmap: https://nmap.org/book/man.html
- فهرست مستندات رسمی Nmap: https://nmap.org/docs.html
- راهنمای Wireshark و TShark: https://www.wireshark.org/docs/man-pages/tshark.html
- مرجع کتابخانه Python 3.13: https://docs.python.org/3.13/library/

این پروژه وابسته یا مورد تأیید رسمی Nmap Project، Wireshark Foundation، Python Software Foundation یا Microsoft نیست.

## پیش‌نیازها

- Windows 10 یا Windows 11؛ پلتفرم هدف فعلی است و هنوز به آزمون گسترده‌تر نیاز دارد.
- Python 3.13.
- Git برای دریافت کد.
- نصب جداگانه Nmap برای یکپارچه‌سازی Nmap.
- نصب Wireshark به همراه TShark برای تحلیل فایل‌های ضبط شبکه.

برنامه باید حتی در نبود ابزارهای اختیاری اجرا شود و پنل مربوطه فقط اعلام کند که ابزار پیدا نشده است.

## نصب و اجرای توسعه‌ای

در PowerShell و داخل پوشه مخزن:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

اجرای آزمون‌ها:

```powershell
python -m unittest discover -s tests -v
```

اگر فعال‌سازی محیط مجازی در PowerShell محدود شده بود، می‌توانید Python داخل همان محیط را مستقیم اجرا کنید:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

## ساخت فایل اجرایی ویندوز

گردش‌کار **Build Windows EXE** در GitHub Actions، Python 3.13 و وابستگی‌ها را نصب می‌کند، آزمون‌ها را اجرا می‌کند و سپس با PyInstaller برنامه را بسته‌بندی می‌کند.

برای اجرای دستی:

1. زبانه **Actions** مخزن را باز کنید.
2. گردش‌کار **Build Windows EXE** را انتخاب کنید.
3. روی **Run workflow** بزنید.
4. منتظر پایان گردش‌کار بمانید.
5. فقط در صورت موفقیت، Artifact با نام **AHM-CyberGuard-X-Windows** را دریافت کنید.

وجود فایل گردش‌کار یا ثبت یک commit اثبات نمی‌کند که EXE با موفقیت ساخته شده است. وضعیت واقعی اجرا را بررسی کنید و فایل خروجی را پیش از انتشار آزمایش کنید.

## نقشه راه

### زیرساخت
- [x] ترمینال‌های واقعی با فرایندهای محلی.
- [x] بررسی سیستم و اتصالات محلی.
- [x] محاسبه هش SHA-256.
- [x] تشخیص Nmap و TShark.
- [x] پروفایل‌های Nmap محدود به localhost.
- [x] تحلیل فایل ضبط انتخاب‌شده با TShark.
- [x] آزمون‌های اولیه ایمنی کاتالوگ.
- [ ] آزمون روی نصب تمیز Windows 10 و 11.
- [ ] مدیریت بهتر چرخه عمر فرایندها و خاموش‌سازی امن.

### تحلیل و گزارش
- [ ] خواندن و پردازش ساختاریافته خروجی XML ابزار Nmap.
- [ ] خلاصه پروتکل‌ها، DNS، مکالمات TCP و فراداده TLS از PCAP/PCAPNG.
- [ ] گزارش JSON و CSV همراه فراداده قابل بازتولید.
- [ ] خروجی PDF اختیاری.
- [ ] بررسی نوع، اندازه، هش و فراداده فایل بدون اجرای آن.
- [ ] امکان حذف یا پوشاندن اطلاعات حساس از گزارش.

### مجوز و استفاده چندکاربره
- [ ] ثبت محدوده ارزیابی مجاز.
- [ ] ثبت مدرک مجوز و تاریخ انقضای آن.
- [ ] نقش کاربران و تاریخچه رویدادها.
- [ ] محدودیت نرخ و هم‌زمانی محافظه‌کارانه.
- [ ] توقف فوری و لغو فرایندهای در حال اجرا.
- [ ] عدم ارائه حالت اسکن آزاد IPهای عمومی.

### زبان و دسترس‌پذیری
- [ ] کاتالوگ ترجمه متمرکز برای فارسی، انگلیسی، چینی ساده‌شده، روسی و عربی.
- [ ] انتخاب زبان هنگام اجرای برنامه.
- [ ] تغییر صحیح چیدمان RTL و LTR.
- [ ] ترجمه خطاها، گزارش‌ها، تاریخ و قالب اعداد.
- [ ] پشتیبانی از صفحه‌کلید و کنتراست خوانا.

### انتشار
- [ ] انتشار نسخه‌های شماره‌دار.
- [ ] فهرست وابستگی‌ها و مجوزها.
- [ ] بررسی قابلیت بازتولید فایل ساخت.
- [ ] ارزیابی امضای کد.
- [ ] آزمون نصب، ارتقا و حذف برنامه در ویندوز.

## حقوق نشر و نشان تجاری

Copyright © 2026 AmirHosseinHajiMoradkhani. این نرم‌افزار تحت مجوز MIT موجود در فایل LICENSE مخزن توزیع می‌شود. مطابق مجوز، اعلان حق نشر و متن مجوز باید همراه نسخه‌ها یا بخش‌های قابل‌توجه نرم‌افزار باقی بماند.

**AHM CyberGuard X™** به‌عنوان نام و نشان مورد ادعای پروژه استفاده می‌شود. نماد ™ به معنی ثبت رسمی علامت تجاری نیست. نام‌ها و نشان‌های اشخاص ثالث متعلق به صاحبان آن‌ها هستند. Nmap، Wireshark، TShark، Python، Windows، PowerShell و CMD فقط برای معرفی ابزارها و پلتفرم‌های سازگار ذکر شده‌اند.

---

# English

## Overview

**AHM CyberGuard X™ ©** is a multilingual Windows cybersecurity workbench being developed to bring together real system inspection, network analysis, file analysis, and defensive reporting.

**For legal and ethical use only.** Use the software only on devices, networks, and IP addresses that you own or are explicitly authorized to assess. Public reachability does not create authorization.

This repository is under active development. It clearly separates implemented features from planned features. Do not interpret the roadmap as a statement that unfinished functionality is already available.

### Languages

- Persian (RTL)
- English (LTR)
- Simplified Chinese
- Russian
- Arabic (RTL)

This README is available in all five languages. The documentation being translated does not mean every application view and dialog is already localized. Full runtime localization remains engineering work.

### Implemented functionality

- PySide6 desktop application with a Persian right-to-left layout.
- Real PowerShell, CMD, and Python subprocess terminals on Windows.
- System information, process listing, and network-connection inspection through psutil.
- SHA-256 hashing of a user-selected file without executing it.
- Detection of installed Nmap and TShark binaries through PATH and common Windows locations.
- Nmap diagnostic profiles currently restricted to 127.0.0.1.
- TShark analysis of a capture file explicitly selected by the user.
- Searchable command profiles and access to the installed Nmap help output.
- GitHub Actions workflow for packaging a Windows executable with PyInstaller.
- Unit tests for selected command-catalog safety properties.

### Not yet complete

- Full translation of every screen and dialog into all five languages.
- Customer authorization and assessment-scope management.
- Comprehensive JSON, CSV, and PDF reporting.
- A complete Windows security-audit module.
- A large command reference with source, version, and documentation provenance.
- Signed installers and broad Windows 10/11 compatibility testing.
- Cloud accounts, multi-user roles, remote orchestration, or a hosted backend.

## Legal and ethical use

AHM CyberGuard X™ is intended for lawful system administration, defensive security, education, and authorized assessment.

1. Assess only systems you own or are explicitly and currently authorized to test.
2. Authorization must identify the exact IP addresses, domains, time window, methods, and test intensity.
3. A publicly reachable IP address is not automatically an authorized target.
4. Do not scan random public IPs, broad Internet ranges, or third-party infrastructure without permission.
5. Follow applicable law, privacy requirements, service terms, and the system owner's rules.
6. Stop if testing causes instability, unexpected load, or disruption.
7. Capture files and reports may contain personal data, tokens, internal addresses, or other sensitive information. Protect them.
8. Retain evidence only as long as necessary and share it only with authorized recipients.

The current Nmap launcher is deliberately restricted to localhost. Any future authorized-target workflow must include explicit scope records, permission evidence, conservative rate limits, audit logs, and a clear stop control. A checkbox alone is not proof of authorization.

Credential theft, malware deployment, destructive activity, stealth, security-control bypass, brute force, and automated exploitation are outside this project's goals.

## Command catalogue: provenance, not inflated counts

The project will not invent command names or promise an arbitrary count such as 5,313. A trustworthy catalogue must be traceable to real software and its documentation.

- Prefer the official manual and help output from the exact installed tool version.
- Record source URL, tool name, version, retrieval date, and relevant manual section.
- Respect source licenses and quotation limits. Summarize instead of copying long passages.
- Extract local help output where practical, then review and classify each entry before making it runnable.
- Separate informational options, defensive diagnostics, file analysis, and actions that can affect other systems.
- Do not automatically turn every documented option into a one-click action.
- Exclude disruptive, intrusive, evasion-oriented, credential-related, and exploit-oriented features from the runnable catalogue.
- Test every runnable profile and pin its permitted target scope.

Official manuals are the source of truth for tool capabilities, but the presence of an option in a manual does not make it appropriate for one-click execution in this application.

### Primary technical references

- Nmap Reference Guide: https://nmap.org/book/man.html
- Nmap documentation index: https://nmap.org/docs.html
- Wireshark / TShark manual: https://www.wireshark.org/docs/man-pages/tshark.html
- Python 3.13 library reference: https://docs.python.org/3.13/library/

This project is not affiliated with or endorsed by the Nmap Project, Wireshark Foundation, Python Software Foundation, or Microsoft.

## Requirements

- Windows 10 or Windows 11. These are the current target platforms; broader compatibility testing is still required.
- Python 3.13.
- Git for source checkout.
- Nmap installed separately for Nmap integration.
- Wireshark with TShark installed separately for capture analysis.

The application should remain launchable when optional external tools are missing and should clearly report unavailable integrations.

## Development setup

Open PowerShell in the repository directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

Run tests:

```powershell
python -m unittest discover -s tests -v
```

If virtual-environment activation is restricted, invoke its Python executable directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

## Windows executable build

The **Build Windows EXE** GitHub Actions workflow installs Python 3.13 and project dependencies, runs the test suite, and packages the application with PyInstaller.

To run it manually:

1. Open the repository's **Actions** tab.
2. Select **Build Windows EXE**.
3. Select **Run workflow**.
4. Wait for completion.
5. Download **AHM-CyberGuard-X-Windows** only when the run succeeds.

A workflow file or commit does not prove that an executable was built successfully. Verify the actual run status and test the artifact before distribution.

## Roadmap

### Foundation
- [x] Real local subprocess terminals.
- [x] Local system and connection inspection.
- [x] SHA-256 file hashing.
- [x] Nmap and TShark detection.
- [x] Localhost-only Nmap profiles.
- [x] TShark analysis of a selected capture.
- [x] Initial command-catalog safety tests.
- [ ] Clean-install testing on Windows 10 and Windows 11.
- [ ] Robust process lifecycle management and graceful shutdown.

### Analysis and reporting
- [ ] Structured Nmap XML import and parsing.
- [ ] PCAP/PCAPNG protocol, DNS, TCP conversation, and TLS-metadata summaries.
- [ ] JSON and CSV reports with reproducible metadata.
- [ ] Optional PDF export.
- [ ] File-type, size, hash, and metadata inspection without execution.
- [ ] Sensitive-data redaction controls.

### Authorization and multi-user readiness
- [ ] Explicit assessment-scope records.
- [ ] Permission evidence and expiry fields.
- [ ] User roles and audit history.
- [ ] Conservative rate and concurrency limits.
- [ ] Immediate stop and cancellation propagation.
- [ ] No unrestricted public-IP scanning mode.

### Localization and accessibility
- [ ] Central translations for Persian, English, Simplified Chinese, Russian, and Arabic.
- [ ] Runtime language selector.
- [ ] Verified RTL/LTR layout switching.
- [ ] Localized errors, reports, dates, and number formats.
- [ ] Keyboard navigation and readable contrast.

### Distribution
- [ ] Versioned releases.
- [ ] Dependency and license inventory.
- [ ] Reproducible-build checks.
- [ ] Code-signing evaluation.
- [ ] Windows installer, upgrade, and uninstall tests.

## Copyright and trademark

Copyright © 2026 AmirHosseinHajiMoradkhani. This software is distributed under the MIT License included in the repository's LICENSE file. The copyright and license notices must remain with copies or substantial portions as required by that license.

**AHM CyberGuard X™** is used as the project's claimed mark. The ™ symbol does not mean a trademark registration has been granted. Third-party names and logos remain the property of their respective owners. Nmap, Wireshark, TShark, Python, Windows, PowerShell, and CMD are referenced only to identify compatible tools and platforms.

---

# 中文

## 项目简介

**AHM CyberGuard X™ ©** 是一个正在开发中的多语言 Windows 网络安全工作台，目标是整合真实的系统检查、网络分析、文件分析和防御性报告功能。

**仅供合法、合乎道德的用途。** 只能检查您拥有的设备、网络和 IP 地址，或您获得明确授权的目标。公网 IP 可以访问，并不代表您有权扫描它。

本仓库仍在积极开发中。本文档会明确区分已经实现的功能和未来计划，避免把尚未完成的功能误认为现有能力。

### 支持语言

- 波斯语（从右向左）
- 英语（从左向右）
- 简体中文
- 俄语
- 阿拉伯语（从右向左）

本 README 提供以上五种语言的说明。README 已翻译并不代表应用中的每个页面和对话框都已完成本地化；完整的运行时多语言支持仍在开发计划中。

### 当前代码中已实现的功能

- 基于 PySide6 的桌面应用，当前界面采用波斯语 RTL 布局。
- Windows 上通过真实子进程运行 PowerShell、CMD 和 Python 终端。
- 使用 psutil 查看系统信息、进程和网络连接。
- 对用户选择的文件计算 SHA-256，不执行该文件。
- 通过 PATH 和常见 Windows 安装目录检测 Nmap 与 TShark。
- 当前 Nmap 诊断配置仅允许扫描 127.0.0.1。
- 使用 TShark 分析用户明确选择的抓包文件。
- 可搜索的命令配置，以及读取本机 Nmap 帮助信息的功能。
- 使用 GitHub Actions 和 PyInstaller 构建 Windows 可执行文件的工作流。
- 对命令目录部分安全属性进行检查的单元测试。

### 尚未完成的功能

- 所有页面和对话框的五种语言完整翻译。
- 客户授权和评估范围管理。
- 完整的 JSON、CSV 和 PDF 报告系统。
- 完整的 Windows 安全审计模块。
- 带有来源、版本和文档出处的大型命令参考库。
- 安装程序签名以及全面的 Windows 10/11 兼容性测试。
- 云账户、多用户角色、远程任务编排或托管后端。

## 合法与道德使用政策

AHM CyberGuard X™ 面向合法系统管理、防御安全、教育和获得授权的安全评估。

1. 只能评估您拥有或明确获得当前有效授权的系统。
2. 授权范围应明确列出 IP 地址、域名、时间窗口、测试方法和强度。
3. 公网 IP 可访问不等于获得扫描授权。
4. 未经许可，不得扫描随机公网 IP、大范围互联网地址段或第三方基础设施。
5. 遵守适用法律、隐私要求、服务条款和系统所有者的规则。
6. 如果测试导致系统不稳定、负载异常或服务中断，应立即停止。
7. 抓包文件和报告可能包含个人信息、令牌、内部地址或其他敏感数据，必须妥善保护。
8. 仅在必要期间保存证据，并只与获得授权的人员分享。

当前 Nmap 启动器被有意限制为 localhost。未来若支持授权目标，必须具备明确的范围记录、授权证明、保守的速率限制、审计日志和清晰的停止控制。单独勾选一个复选框不能证明获得了授权。

窃取凭据、部署恶意软件、破坏系统、隐蔽操作、绕过安全控制、暴力破解和自动化利用不属于本项目目标。

## 命令目录：重视来源，不追求虚假数量

项目不会虚构命令，也不会承诺诸如 5313 这样的任意数量。可靠的命令目录必须能够追溯到真实软件及其文档。

- 优先使用官方手册和当前安装版本的帮助输出。
- 记录来源网址、工具名称、版本、获取日期和相关手册章节。
- 遵守来源的许可证和引用限制；应总结内容，而不是复制大段原文。
- 在可行时提取本机帮助输出，并在命令可执行之前进行审核和分类。
- 区分信息查询、防御性诊断、文件分析和可能影响其他系统的操作。
- 不要自动将所有文档选项都变成一键执行操作。
- 可执行目录应排除破坏性、侵入性、规避检测、凭据相关和漏洞利用功能。
- 每个可执行配置都必须经过测试，并明确限定允许的目标范围。

官方手册是工具功能的权威来源，但某个选项出现在手册中，并不意味着它适合在本应用中一键执行。

### 主要技术参考资料

- Nmap 参考指南：https://nmap.org/book/man.html
- Nmap 官方文档索引：https://nmap.org/docs.html
- Wireshark / TShark 手册：https://www.wireshark.org/docs/man-pages/tshark.html
- Python 3.13 标准库参考：https://docs.python.org/3.13/library/

本项目与 Nmap Project、Wireshark Foundation、Python Software Foundation 或 Microsoft 没有隶属或官方认可关系。

## 环境要求

- Windows 10 或 Windows 11；这是当前目标平台，仍需更全面的兼容性测试。
- Python 3.13。
- 用于获取源代码的 Git。
- Nmap 集成需要单独安装 Nmap。
- 抓包分析需要单独安装包含 TShark 的 Wireshark。

即使缺少可选外部工具，应用也应能够启动，并清楚提示相应集成不可用。

## 开发环境安装

在仓库目录中打开 PowerShell：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

运行测试：

```powershell
python -m unittest discover -s tests -v
```

如果当前环境不允许激活虚拟环境，可以直接调用虚拟环境中的 Python：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

## 构建 Windows 可执行文件

GitHub Actions 中的 **Build Windows EXE** 工作流会安装 Python 3.13 和项目依赖，运行测试，然后使用 PyInstaller 打包应用。

手动运行步骤：

1. 打开仓库的 **Actions** 页面。
2. 选择 **Build Windows EXE**。
3. 点击 **Run workflow**。
4. 等待工作流完成。
5. 只有在运行成功时，才下载 **AHM-CyberGuard-X-Windows** Artifact。

工作流文件或一次代码提交并不能证明 EXE 已成功构建。发布前必须检查实际运行状态并测试生成的文件。

## 开发路线图

### 基础功能
- [x] 真实本地子进程终端。
- [x] 本地系统和网络连接检查。
- [x] SHA-256 文件哈希。
- [x] Nmap 与 TShark 检测。
- [x] 仅限 localhost 的 Nmap 配置。
- [x] 分析用户选择的 TShark 抓包文件。
- [x] 初步命令目录安全测试。
- [ ] 在全新安装的 Windows 10 和 Windows 11 上测试。
- [ ] 改进进程生命周期管理和安全退出。

### 分析与报告
- [ ] 结构化导入和解析 Nmap XML。
- [ ] PCAP/PCAPNG 协议、DNS、TCP 会话和 TLS 元数据摘要。
- [ ] 带可复现元数据的 JSON 和 CSV 报告。
- [ ] 可选 PDF 导出。
- [ ] 不执行文件的类型、大小、哈希和元数据检查。
- [ ] 报告敏感信息脱敏控制。

### 授权与多用户准备
- [ ] 明确的评估范围记录。
- [ ] 授权证明和有效期字段。
- [ ] 用户角色和审计历史。
- [ ] 保守的速率和并发限制。
- [ ] 立即停止和取消任务机制。
- [ ] 不提供不受限制的公网 IP 扫描模式。

### 多语言与无障碍
- [ ] 波斯语、英语、简体中文、俄语和阿拉伯语集中翻译目录。
- [ ] 运行时语言选择器。
- [ ] 经过验证的 RTL/LTR 布局切换。
- [ ] 错误、报告、日期和数字格式本地化。
- [ ] 键盘导航和清晰的对比度。

### 发布
- [ ] 带版本号的发布。
- [ ] 依赖和许可证清单。
- [ ] 可重复构建检查。
- [ ] 代码签名评估。
- [ ] Windows 安装、升级和卸载测试。

## 版权与商标声明

Copyright © 2026 AmirHosseinHajiMoradkhani。本软件依据仓库 LICENSE 文件中的 MIT License 发布。根据该许可证的要求，复制或分发软件的副本或重要部分时，必须保留版权声明和许可证文本。

**AHM CyberGuard X™** 作为本项目主张使用的名称和标识。™ 符号并不表示该商标已经正式注册。第三方名称和标识归各自所有者所有。Nmap、Wireshark、TShark、Python、Windows、PowerShell 和 CMD 仅用于标识兼容工具与平台。

---

# Русский

## О проекте

**AHM CyberGuard X™ ©** — разрабатываемая многоязычная рабочая среда кибербезопасности для Windows. Её цель — объединить реальные средства проверки системы, анализа сети, анализа файлов и защитной отчётности.

**Только для законного и этичного использования.** Используйте программу только для устройств, сетей и IP-адресов, которыми вы владеете или на проверку которых получили явное разрешение. Доступность публичного IP-адреса не означает разрешение на сканирование.

Репозиторий активно развивается. В документации отдельно указаны реализованные функции и планы, чтобы незавершённые возможности не воспринимались как готовые.

### Поддерживаемые языки

- Персидский (RTL)
- Английский (LTR)
- Упрощённый китайский
- Русский
- Арабский (RTL)

README представлен на всех пяти языках. Перевод документации не означает, что каждый экран и диалог приложения уже локализован. Полная локализация интерфейса остаётся задачей разработки.

### Реализованные возможности текущего кода

- Настольное приложение на PySide6 с персидской компоновкой RTL.
- Реальные терминалы PowerShell, CMD и Python через отдельные процессы Windows.
- Просмотр сведений о системе, процессов и сетевых соединений с помощью psutil.
- Вычисление SHA-256 выбранного пользователем файла без его запуска.
- Поиск установленных Nmap и TShark через PATH и распространённые каталоги Windows.
- Профили Nmap, в текущей версии ограниченные адресом 127.0.0.1.
- Анализ выбранного пользователем файла захвата трафика с помощью TShark.
- Поиск по профилям и получение справки установленной версии Nmap.
- Сценарий GitHub Actions для сборки Windows-приложения с PyInstaller.
- Модульные тесты для проверки отдельных свойств безопасности каталога команд.

### Ещё не реализовано

- Полный перевод каждого экрана и диалога на все пять языков.
- Управление разрешениями клиентов и областью оценки.
- Полноценная отчётность JSON, CSV и PDF.
- Полный модуль аудита безопасности Windows.
- Большой справочник команд с указанием источников, версий и документации.
- Подписанные установщики и широкое тестирование совместимости с Windows 10/11.
- Облачные учётные записи, роли пользователей, удалённое управление или размещённый сервер.

## Политика законного и этичного использования

AHM CyberGuard X™ предназначен для законного администрирования систем, защитной безопасности, обучения и проверок с разрешения владельца.

1. Проверяйте только системы, которыми владеете или на тестирование которых у вас есть явное и действующее разрешение.
2. Разрешение должно точно определять IP-адреса, домены, период времени, методы и интенсивность проверки.
3. Доступность публичного IP-адреса не означает разрешение на его сканирование.
4. Не сканируйте случайные публичные IP-адреса, большие диапазоны Интернета или инфраструктуру третьих лиц без разрешения.
5. Соблюдайте применимое законодательство, требования конфиденциальности, условия сервисов и правила владельца системы.
6. Немедленно остановите проверку, если она вызывает нестабильность, неожиданную нагрузку или сбой.
7. Файлы захвата трафика и отчёты могут содержать персональные данные, токены, внутренние адреса и другую конфиденциальную информацию. Защищайте их.
8. Храните доказательства только необходимое время и передавайте их только уполномоченным получателям.

Текущий запуск Nmap намеренно ограничен localhost. Будущий режим авторизованных целей должен включать точную область проверки, подтверждение разрешения, консервативные ограничения скорости, журнал аудита и понятную кнопку остановки. Одной отметки в поле недостаточно для подтверждения разрешения.

Кража учётных данных, распространение вредоносного ПО, разрушительные действия, скрытность, обход средств защиты, перебор паролей и автоматическая эксплуатация уязвимостей не входят в цели проекта.

## Каталог команд: подтверждённые источники вместо искусственных чисел

Проект не будет придумывать названия команд или обещать произвольное количество, например 5313. Надёжный каталог должен иметь проверяемую связь с реальным программным обеспечением и его документацией.

- В первую очередь используются официальные руководства и справка установленной версии инструмента.
- Для каждой записи фиксируются URL источника, название инструмента, версия, дата получения и соответствующий раздел документации.
- Необходимо соблюдать лицензии источников и ограничения на цитирование; вместо копирования больших фрагментов следует делать краткое изложение.
- При возможности локальная справка извлекается автоматически, после чего каждая запись проверяется и классифицируется до включения в исполняемый каталог.
- Информационные параметры, защитная диагностика, анализ файлов и действия, способные повлиять на другие системы, разделяются.
- Нельзя автоматически превращать все документированные параметры в действия, запускаемые одной кнопкой.
- Из исполняемого каталога исключаются разрушительные, навязчивые, маскирующие, связанные с кражей учётных данных и эксплуатацией уязвимостей функции.
- Каждый исполняемый профиль должен быть протестирован и иметь строго определённую область допустимых целей.

Официальная документация является главным источником сведений о возможностях инструмента, но наличие параметра в руководстве не означает, что его следует запускать одной кнопкой в этом приложении.

### Основные технические источники

- Справочник Nmap: https://nmap.org/book/man.html
- Официальная документация Nmap: https://nmap.org/docs.html
- Руководство Wireshark / TShark: https://www.wireshark.org/docs/man-pages/tshark.html
- Справочник библиотеки Python 3.13: https://docs.python.org/3.13/library/

Проект не связан с Nmap Project, Wireshark Foundation, Python Software Foundation или Microsoft и не одобрен ими.

## Требования

- Windows 10 или Windows 11. Это целевые платформы проекта; требуется дополнительное тестирование совместимости.
- Python 3.13.
- Git для получения исходного кода.
- Для интеграции Nmap необходимо отдельно установить Nmap.
- Для анализа захватов необходимо отдельно установить Wireshark вместе с TShark.

Приложение должно запускаться и при отсутствии необязательных внешних инструментов, сообщая, что соответствующая интеграция недоступна.

## Настройка разработки

Откройте PowerShell в каталоге репозитория:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

Запуск тестов:

```powershell
python -m unittest discover -s tests -v
```

Если активация виртуального окружения запрещена настройками PowerShell, используйте Python непосредственно из виртуального окружения:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

## Сборка исполняемого файла Windows

Рабочий процесс GitHub Actions **Build Windows EXE** устанавливает Python 3.13 и зависимости проекта, запускает тесты и упаковывает приложение с помощью PyInstaller.

Чтобы запустить сборку вручную:

1. Откройте вкладку **Actions** репозитория.
2. Выберите **Build Windows EXE**.
3. Нажмите **Run workflow**.
4. Дождитесь завершения процесса.
5. Скачивайте **AHM-CyberGuard-X-Windows** только после успешного завершения.

Наличие файла workflow или commit не доказывает успешную сборку EXE. Перед распространением проверьте фактический статус запуска и протестируйте полученный файл.

## План развития

### Основа
- [x] Реальные локальные терминалы на отдельных процессах.
- [x] Проверка локальной системы и сетевых соединений.
- [x] Хеширование файлов SHA-256.
- [x] Обнаружение Nmap и TShark.
- [x] Профили Nmap только для localhost.
- [x] Анализ выбранного файла захвата через TShark.
- [x] Первичные тесты безопасности каталога команд.
- [ ] Проверка на чистых установках Windows 10 и Windows 11.
- [ ] Надёжное управление жизненным циклом процессов и корректное завершение.

### Анализ и отчётность
- [ ] Структурированный импорт и разбор XML Nmap.
- [ ] Сводки протоколов, DNS, TCP-диалогов и метаданных TLS из PCAP/PCAPNG.
- [ ] Отчёты JSON и CSV с воспроизводимыми метаданными.
- [ ] Дополнительный экспорт PDF.
- [ ] Проверка типа, размера, хеша и метаданных файла без его запуска.
- [ ] Средства удаления конфиденциальных данных из отчётов.

### Разрешения и многопользовательская готовность
- [ ] Записи точной области разрешённой проверки.
- [ ] Поля подтверждения разрешения и срока его действия.
- [ ] Роли пользователей и история аудита.
- [ ] Консервативные ограничения скорости и параллельности.
- [ ] Немедленная остановка и отмена выполняемых задач.
- [ ] Отсутствие режима неограниченного сканирования публичных IP.

### Локализация и доступность
- [ ] Единый каталог переводов на персидский, английский, упрощённый китайский, русский и арабский.
- [ ] Переключатель языка во время работы приложения.
- [ ] Проверенное переключение RTL/LTR.
- [ ] Локализация ошибок, отчётов, дат и числовых форматов.
- [ ] Навигация с клавиатуры и читаемый контраст.

### Распространение
- [ ] Версионированные релизы.
- [ ] Инвентаризация зависимостей и лицензий.
- [ ] Проверки воспроизводимости сборки.
- [ ] Оценка подписывания кода.
- [ ] Тесты установки, обновления и удаления в Windows.

## Уведомление об авторских правах и товарном знаке

Copyright © 2026 AmirHosseinHajiMoradkhani. Программа распространяется по лицензии MIT, приведённой в файле LICENSE репозитория. В соответствии с лицензией уведомление об авторских правах и текст лицензии должны сохраняться в копиях или существенных частях программы.

**AHM CyberGuard X™** используется как заявленное название и обозначение проекта. Символ ™ не означает, что товарный знак официально зарегистрирован. Названия и логотипы третьих лиц принадлежат их владельцам. Nmap, Wireshark, TShark, Python, Windows, PowerShell и CMD упоминаются только для обозначения совместимых инструментов и платформ.

---

# العربية

## نبذة عن المشروع

**AHM CyberGuard X™ ©** هو بيئة عمل متعددة اللغات للأمن السيبراني على Windows، وما زال قيد التطوير. يهدف إلى جمع فحص النظام الحقيقي، وتحليل الشبكات، وتحليل الملفات، وإعداد التقارير الدفاعية في تطبيق واحد.

**للاستخدام القانوني والأخلاقي فقط.** استخدم البرنامج فقط على الأجهزة والشبكات وعناوين IP التي تملكها أو لديك تصريح صريح بفحصها. إمكانية الوصول إلى عنوان IP عام لا تعني امتلاك الإذن لفحصه.

هذا المستودع قيد التطوير النشط. تميّز هذه الوثيقة بوضوح بين الوظائف المنفذة والميزات المخطط لها، حتى لا تُعرض الوظائف غير المكتملة على أنها جاهزة.

### اللغات المدعومة

- الفارسية (من اليمين إلى اليسار)
- الإنجليزية (من اليسار إلى اليمين)
- الصينية المبسطة
- الروسية
- العربية (من اليمين إلى اليسار)

يتوفر ملف README باللغات الخمس. ترجمة الوثائق لا تعني أن كل شاشة ومربع حوار في التطبيق قد تمت ترجمته بالفعل؛ ما زال التعريب الكامل لواجهة التشغيل ضمن أعمال التطوير.

### الوظائف المنفذة في الشيفرة الحالية

- تطبيق سطح مكتب مبني على PySide6 بتخطيط فارسي من اليمين إلى اليسار.
- تشغيل حقيقي لمحطات PowerShell وCMD وPython عبر عمليات فرعية على Windows.
- عرض معلومات النظام والعمليات واتصالات الشبكة باستخدام psutil.
- حساب SHA-256 لملف يختاره المستخدم دون تشغيل الملف.
- اكتشاف ملفات Nmap وTShark التنفيذية عبر PATH ومسارات Windows الشائعة.
- ملفات تعريف Nmap محدودة حاليًا بعنوان 127.0.0.1 فقط.
- تحليل ملف التقاط يختاره المستخدم صراحة باستخدام TShark.
- البحث في ملفات التعريف وعرض المساعدة الفعلية لنسخة Nmap المثبتة.
- سير عمل GitHub Actions لبناء ملف تنفيذي لنظام Windows باستخدام PyInstaller.
- اختبارات وحدات للتحقق من بعض خصائص السلامة في فهرس الأوامر.

### ميزات لم تكتمل بعد

- الترجمة الكاملة لكل شاشة ومربع حوار إلى اللغات الخمس.
- إدارة تفويض العملاء ونطاق التقييم.
- نظام تقارير شامل بصيغ JSON وCSV وPDF.
- وحدة تدقيق أمني متكاملة لنظام Windows.
- مرجع أوامر كبير موثق بالمصادر والإصدارات وأقسام الأدلة.
- توقيع ملفات التثبيت واختبارات توافق موسعة مع Windows 10 و11.
- حسابات سحابية وأدوار متعددة المستخدمين وتنسيق مهام عن بُعد أو خادم مستضاف.

## سياسة الاستخدام القانوني والأخلاقي

تم تصميم AHM CyberGuard X™ لإدارة الأنظمة بصورة قانونية، والأمن الدفاعي، والتعليم، والتقييمات المصرح بها.

1. افحص فقط الأنظمة التي تملكها أو لديك تصريح صريح وساري لاختبارها.
2. يجب أن يحدد التصريح عناوين IP والنطاقات والفترة الزمنية والأساليب وشدة الاختبار بدقة.
3. إمكانية الوصول إلى عنوان IP عام لا تعني وجود إذن لفحصه.
4. لا تفحص عناوين IP عامة عشوائية أو نطاقات إنترنت واسعة أو بنية تحتية لطرف ثالث دون تصريح.
5. التزم بالقوانين المعمول بها ومتطلبات الخصوصية وشروط الخدمات وقواعد مالك النظام.
6. أوقف الاختبار فورًا إذا تسبب في عدم استقرار أو حمل غير متوقع أو تعطيل.
7. قد تحتوي ملفات التقاط الشبكة والتقارير على بيانات شخصية أو رموز وصول أو عناوين داخلية أو معلومات حساسة أخرى. احمها جيدًا.
8. احتفظ بالأدلة للمدة الضرورية فقط وشاركها مع الجهات المخولة فقط.

تم تقييد مشغل Nmap الحالي عمدًا ليعمل على localhost فقط. يجب أن تتضمن أي ميزة مستقبلية للأهداف المصرح بها نطاقًا واضحًا وسجلات إثبات الإذن وحدودًا محافظة لمعدل الطلبات وسجل تدقيق وزر إيقاف واضحًا. تحديد مربع اختيار وحده لا يثبت وجود تصريح.

سرقة بيانات الاعتماد ونشر البرمجيات الضارة والأنشطة التخريبية والتخفي وتجاوز ضوابط الأمان وتخمين كلمات المرور والاستغلال الآلي ليست من أهداف هذا المشروع.

## فهرس الأوامر: توثيق المصادر بدل تضخيم الأعداد

لن يخترع المشروع أسماء أوامر ولن يعدد رقمًا اعتباطيًا مثل 5313. يجب أن يكون فهرس الأوامر الموثوق قابلًا للتتبع إلى برامج حقيقية ووثائقها.

- تعطى الأولوية للدليل الرسمي ومخرجات المساعدة للإصدار المثبت من الأداة نفسها.
- يسجل لكل عنصر رابط المصدر واسم الأداة والإصدار وتاريخ الحصول والقسم المرتبط في الدليل.
- يجب احترام تراخيص المصادر وحدود الاقتباس؛ ويُفضّل التلخيص بدل نسخ مقاطع طويلة.
- يمكن استخراج المساعدة المحلية عند الإمكان، ثم مراجعة كل عنصر وتصنيفه قبل جعله قابلًا للتنفيذ.
- تفصل الخيارات المعلوماتية والتشخيصات الدفاعية وتحليل الملفات والعمليات التي قد تؤثر في أنظمة أخرى.
- لا تتحول كل الخيارات الموثقة تلقائيًا إلى أزرار تنفيذ بنقرة واحدة.
- تُستبعد من الفهرس التنفيذي الميزات التخريبية والتطفلية والمتعلقة بالتخفي أو سرقة بيانات الاعتماد أو استغلال الثغرات.
- يجب اختبار كل ملف تعريف تنفيذي وتحديد نطاق أهدافه المسموح به.

الوثائق الرسمية هي المرجع الأساسي لقدرات الأداة، لكن وجود خيار في الدليل لا يعني أنه مناسب للتنفيذ بنقرة واحدة داخل هذا التطبيق.

### المراجع التقنية الأساسية

- دليل Nmap المرجعي: https://nmap.org/book/man.html
- فهرس وثائق Nmap الرسمية: https://nmap.org/docs.html
- دليل Wireshark / TShark: https://www.wireshark.org/docs/man-pages/tshark.html
- مرجع مكتبة Python 3.13: https://docs.python.org/3.13/library/

هذا المشروع غير تابع إلى Nmap Project أو Wireshark Foundation أو Python Software Foundation أو Microsoft، ولا يحظى بتأييد رسمي منها.

## المتطلبات

- Windows 10 أو Windows 11؛ وهما المنصتان المستهدفتان حاليًا، وما زالت هناك حاجة إلى اختبارات توافق أوسع.
- Python 3.13.
- Git للحصول على الشيفرة المصدرية.
- يجب تثبيت Nmap بشكل مستقل لاستخدام تكامله.
- يجب تثبيت Wireshark مع TShark بشكل مستقل لتحليل ملفات الالتقاط.

ينبغي أن يظل التطبيق قادرًا على بدء التشغيل حتى عند غياب الأدوات الخارجية الاختيارية، مع توضيح أن التكامل غير متاح.

## إعداد بيئة التطوير

افتح PowerShell داخل مجلد المستودع:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

لتشغيل الاختبارات:

```powershell
python -m unittest discover -s tests -v
```

إذا كانت إعدادات PowerShell تمنع تفعيل البيئة الافتراضية، شغّل Python الموجود داخلها مباشرة:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

## بناء الملف التنفيذي لنظام Windows

يقوم سير العمل **Build Windows EXE** في GitHub Actions بتثبيت Python 3.13 واعتماديات المشروع، وتشغيل الاختبارات، ثم تغليف التطبيق باستخدام PyInstaller.

لتشغيل البناء يدويًا:

1. افتح تبويب **Actions** في المستودع.
2. اختر **Build Windows EXE**.
3. اضغط **Run workflow**.
4. انتظر اكتمال سير العمل.
5. نزّل **AHM-CyberGuard-X-Windows** فقط إذا انتهى التشغيل بنجاح.

وجود ملف سير العمل أو commit لا يثبت نجاح بناء EXE. تحقق من حالة التشغيل الفعلية واختبر الملف الناتج قبل توزيعه.

## خارطة الطريق

### الأساسيات
- [x] محطات طرفية محلية حقيقية عبر عمليات فرعية.
- [x] فحص النظام المحلي واتصالات الشبكة.
- [x] حساب SHA-256 للملفات.
- [x] اكتشاف Nmap وTShark.
- [x] ملفات تعريف Nmap مقتصرة على localhost.
- [x] تحليل ملف التقاط يختاره المستخدم باستخدام TShark.
- [x] اختبارات أولية لسلامة فهرس الأوامر.
- [ ] الاختبار على تثبيت نظيف لنظامي Windows 10 وWindows 11.
- [ ] تحسين إدارة دورة حياة العمليات والإغلاق الآمن.

### التحليل والتقارير
- [ ] استيراد وتحليل XML الخاص بـ Nmap بصورة منظمة.
- [ ] ملخصات البروتوكولات وDNS ومحادثات TCP وبيانات TLS الوصفية من PCAP/PCAPNG.
- [ ] تقارير JSON وCSV مع بيانات وصفية قابلة لإعادة الإنتاج.
- [ ] تصدير PDF اختياري.
- [ ] فحص نوع الملف وحجمه وبصمته وبياناته الوصفية دون تشغيله.
- [ ] أدوات لإخفاء البيانات الحساسة من التقارير.

### التصاريح والاستعداد لعدة مستخدمين
- [ ] سجلات واضحة لنطاق التقييم المصرح به.
- [ ] حقول إثبات التصريح وتاريخ انتهائه.
- [ ] أدوار المستخدمين وسجل التدقيق.
- [ ] حدود محافظة لمعدل الطلبات والتزامن.
- [ ] إيقاف فوري وإلغاء المهام الجارية.
- [ ] عدم توفير وضع مسح غير محدود لعناوين IP العامة.

### اللغات وإمكانية الوصول
- [ ] فهرس ترجمة مركزي للفارسية والإنجليزية والصينية المبسطة والروسية والعربية.
- [ ] محدد لغة أثناء تشغيل التطبيق.
- [ ] تبديل RTL/LTR بعد التحقق منه.
- [ ] ترجمة الأخطاء والتقارير والتواريخ وتنسيق الأرقام.
- [ ] دعم التنقل بلوحة المفاتيح وتباين واضح.

### التوزيع
- [ ] إصدارات مرقمة.
- [ ] جرد الاعتماديات والتراخيص.
- [ ] فحوصات قابلية إعادة بناء الحزمة.
- [ ] تقييم توقيع الشيفرة.
- [ ] اختبارات تثبيت Windows والترقية وإزالة التثبيت.

## إشعار حقوق النشر والعلامة التجارية

Copyright © 2026 AmirHosseinHajiMoradkhani. يتم توزيع هذا البرنامج بموجب رخصة MIT الموجودة في ملف LICENSE داخل المستودع. ووفقًا للرخصة، يجب الإبقاء على إشعار حقوق النشر ونص الرخصة مع النسخ أو الأجزاء الجوهرية من البرنامج.

يُستخدم **AHM CyberGuard X™** بوصفه الاسم والعلامة التي يطالب بها المشروع. لا يعني الرمز ™ أن العلامة التجارية مسجلة رسميًا. تعود أسماء وشعارات الجهات الخارجية إلى مالكيها. وتُذكر Nmap وWireshark وTShark وPython وWindows وPowerShell وCMD فقط لتحديد الأدوات والمنصات المتوافقة.

## رابط خط فرمان (CLI)

علاوه بر رابط گرافیکی، ابزارهای دفاعی از ترمینال نیز اجرا می‌شوند. در پوشه پروژه:

```powershell
python -m pip install -r requirements.txt
python cli.py --help
python cli.py --version
python cli.py system
python cli.py network
python cli.py hash .\file-to-check.bin
python cli.py windows-audit
python cli.py tools
python cli.py nmap-localhost
python cli.py pcap-summary .\capture.pcapng
python cli.py android-devices
python cli.py android-inventory --device SERIAL_FROM_ADB
python cli.py android-pair 192.168.1.20:37123
python cli.py android-connect 192.168.1.20:41235
python cli.py gui
```

کد جفت‌سازی اندروید با ورودی مخفی ترمینال دریافت می‌شود و در متن فرمان قرار نمی‌گیرد. جفت‌سازی همچنان نیازمند فعال‌سازی Wireless debugging و تأیید روی خود گوشی است. برای ممیزی اندروید، serial دقیق خروجی `android-devices` را وارد کن. پروفایل Nmap فقط `127.0.0.1` را هدف می‌گیرد و هدف راه‌دور نمی‌پذیرد. TShark فقط فایل ضبطی را می‌خواند که خود کاربر انتخاب کرده است.

GitHub Actions دو فایل اجرایی ویندوز می‌سازد: نسخه گرافیکی و نسخه CLI. اجرای workflow روی tagهای `v*` ساخت ویندوز و انتشار GitHub Release همراه با فایل‌های EXE و manifest هش SHA-256 را انجام می‌دهد. برای انتشار، یک maintainer باید tag نسخه را push کند.


## Kali Linux / Linux build

The repository includes a Linux desktop/CLI path intended for Kali Linux and other Debian-based distributions. The Linux GUI uses Bash and Zsh terminal tabs when installed, plus the Python REPL. The platform-specific audit performs read-only checks for AppArmor, UFW, nftables, Fail2ban, and Secure Boot status. Results depend on installed tools and current-user permissions; unavailable checks are reported rather than silently treated as secure.

Build locally on Kali Linux:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip build-essential cmake nmap wireshark adb
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt pyinstaller
python -m unittest discover -s tests -v
python main.py
```

For the CLI, run `python cli.py --help`. The `linux-audit` command is read-only. Nmap remains deliberately fixed to `127.0.0.1`; TShark reads only a capture file explicitly selected by the user. Zsh, TShark, and ADB are optional dependencies. GitHub Actions builds Linux binaries on Ubuntu 24.04; validate the artifact on the target Kali release before relying on it.
