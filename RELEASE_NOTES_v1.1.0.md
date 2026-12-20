# AHM CyberGuard X 1.1.0

## Added
- Kali Linux and Debian-family desktop support.
- Read-only Linux security posture snapshot for AppArmor, UFW, nftables, Fail2ban, and Secure Boot status.
- Bash and Zsh terminal tabs when installed.
- Linux CLI command: `linux-audit`.
- GitHub Actions workflow for Linux GUI and CLI binaries, including the native C++ shared library.

## Notes
- Linux builds are produced on Ubuntu 24.04 for compatibility testing on Kali Linux; the artifact is not represented as tested on every Kali release.
- Optional dependencies (Nmap, TShark, ADB, llama.cpp, GGUF model) remain separately installed.
- Nmap execution remains restricted to localhost; packet analysis reads only a user-selected capture file.
- The Linux audit is read-only and does not change security configuration.
