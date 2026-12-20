# AHM CyberGuard X v1.0.0

## Initial public Windows release candidate

### Included
- Persian-first PySide6 desktop workbench with real PowerShell, CMD and Python terminals.
- Local system and file SHA-256 inspection.
- Read-only Windows security posture audit.
- Android read-only device inventory through user-approved USB or Wireless ADB pairing.
- Passive local network inventory with JSON and CSV export.
- Nmap profile restricted to 127.0.0.1.
- TShark analysis of a user-selected PCAP/PCAPNG capture.
- Offline local AI integration through llama.cpp and optional user-selected GGUF models.
- Separate terminal CLI with help, local diagnostics, reports, Android ADB inventory, localhost-only Nmap and selected-capture analysis.
- Windows GUI and CLI executable builds, plus SHA-256 manifest.

### Important limitations
- Nmap and TShark must be installed separately.
- ADB / Android Platform Tools must be installed separately. Wireless debugging must be enabled and approved on the phone.
- llama.cpp and model weights are optional external downloads and are not bundled.
- The application has not been independently security-audited or tested on every Windows 10/11 device.
- This release is for lawful defensive use on owned or explicitly authorized systems only.
