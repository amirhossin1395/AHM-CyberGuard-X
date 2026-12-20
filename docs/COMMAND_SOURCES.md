# © 2026 AmirHosseinHajiMoradkhani
# AHM CyberGuard X™ — Command Source Register

## Purpose

This register records authoritative sources used to research command-line capabilities. It does not copy complete manuals into this repository and does not imply that every documented option is safe to expose as a runnable action.

## Official sources

| Tool / language | Official source | Use in this project |
|---|---|---|
| Nmap | https://nmap.org/book/man.html | Verify option names and behavior; local installed `nmap --help` is preferred for version-specific output. |
| Nmap documentation index | https://nmap.org/docs.html | Locate official guides and translations. |
| TShark | https://www.wireshark.org/docs/man-pages/tshark.html | Verify capture-reading, field-output, and statistics options. |
| Python 3.13 | https://docs.python.org/3.13/library/ | Verify standard-library APIs and runtime behavior. |

## Provenance requirements for every future catalogue entry

Each new entry should include:

- Tool and exact version.
- Official documentation URL and section.
- Date the source was checked.
- A concise original description.
- Exact argument vector (never a shell-concatenated string).
- Expected input and output.
- Whether it reads local data or interacts with a target.
- Scope restrictions and resource limits.
- Automated test coverage and review status.

## Collection workflow

1. Query the official help output or manual for the installed version.
2. Parse candidate option names and descriptions without copying large manual sections.
3. Classify candidates as informational, local defensive diagnostics, file analysis, or network-interacting.
4. Exclude features that are destructive, exploitative, stealth-oriented, credential-focused, or designed to bypass security controls.
5. For network-interacting profiles, require a narrow authorized scope and conservative execution limits.
6. Add a profile only after review and tests.
7. Record source/version/date metadata with the profile.

A command is not safe merely because it is documented. The catalogue is intentionally curated and will not promise a fabricated total such as 5,313 entries.
