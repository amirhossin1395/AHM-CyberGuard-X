# © 2026 AmirHosseinHajiMoradkhani
"""AHM CyberGuard X command-line interface: local defensive diagnostics only."""
import argparse
import getpass
import hashlib
import json
import os
import platform
import shutil
import socket
import subprocess
import sys
from pathlib import Path
import psutil

APP_VERSION = "1.0.0"

def emit(data):
    print(json.dumps(data, ensure_ascii=False, indent=2, default=str))

def system_info():
    processes = []
    for proc in list(psutil.process_iter(["pid", "name", "username"]))[:100]:
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return {"version": APP_VERSION, "os": platform.platform(),
            "python": platform.python_version(), "hostname": socket.gethostname(),
            "processor": platform.processor(), "cpu_count": psutil.cpu_count(),
            "memory_total": psutil.virtual_memory().total, "processes": processes,
            "scope": "local read-only system information"}

def hash_file(filename):
    path = Path(filename).expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return {"file": str(path), "size_bytes": path.stat().st_size,
            "sha256": digest.hexdigest(),
            "scope": "file is read as data; it is never executed"}

def network_info():
    from network_audit import collect_network_snapshot
    return collect_network_snapshot()

def windows_audit():
    if os.name != "nt":
        raise RuntimeError("windows-audit is available only on Windows.")
    powershell = shutil.which("powershell.exe") or shutil.which("pwsh.exe")
    if not powershell:
        raise RuntimeError("PowerShell was not found.")
    from windows_audit import POWERSHELL_AUDIT
    result = subprocess.run([powershell, "-NoLogo", "-NoProfile", "-NonInteractive",
                             "-Command", POWERSHELL_AUDIT],
                            capture_output=True, text=True, encoding="utf-8",
                            errors="replace", timeout=60, shell=False)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or "PowerShell audit failed")
    return json.loads(result.stdout.strip())

def find_nmap():
    return shutil.which("nmap") or next(
        (p for p in (r"C:\Program Files (x86)\Nmap\nmap.exe",
                     r"C:\Program Files\Nmap\nmap.exe") if Path(p).is_file()), None)

def nmap_localhost():
    executable = find_nmap()
    if not executable:
        raise RuntimeError("Nmap was not found. Install Nmap and add it to PATH.")
    result = subprocess.run([executable, "-sV", "-T3", "127.0.0.1"],
                            capture_output=True, text=True, encoding="utf-8",
                            errors="replace", timeout=180, shell=False)
    return {"command_scope": "127.0.0.1 only", "returncode": result.returncode,
            "stdout": result.stdout, "stderr": result.stderr}

def pcap_summary(filename):
    executable = shutil.which("tshark") or next(
        (p for p in (r"C:\Program Files\Wireshark\tshark.exe",
                     r"C:\Program Files (x86)\Wireshark\tshark.exe") if Path(p).is_file()), None)
    if not executable:
        raise RuntimeError("TShark was not found. Install Wireshark with TShark.")
    path = Path(filename).expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Capture file not found: {path}")
    result = subprocess.run([executable, "-r", str(path), "-c", "100", "-T", "fields",
                             "-e", "frame.number", "-e", "frame.time", "-e", "ip.src",
                             "-e", "ip.dst", "-e", "_ws.col.Protocol", "-e", "_ws.col.Info"],
                            capture_output=True, text=True, encoding="utf-8",
                            errors="replace", timeout=90, shell=False)
    return {"capture": str(path), "packet_limit": 100, "returncode": result.returncode,
            "stdout": result.stdout, "stderr": result.stderr,
            "scope": "reads only the user-selected capture file"}

def adb_command(args, timeout=40):
    adb = shutil.which("adb")
    if not adb:
        raise RuntimeError("ADB was not found. Install Android Platform Tools or add adb to PATH.")
    result = subprocess.run([adb, *args], capture_output=True, text=True,
                            encoding="utf-8", errors="replace", timeout=timeout, shell=False)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or "ADB command failed")
    return result.stdout.strip()

def android_inventory(device):
    if not device:
        raise ValueError("An explicit --device serial is required.")
    props = {}
    for key, prop in {"manufacturer":"ro.product.manufacturer",
                      "model":"ro.product.model",
                      "android_version":"ro.build.version.release",
                      "api_level":"ro.build.version.sdk",
                      "security_patch":"ro.build.version.security_patch",
                      "encryption_state":"ro.crypto.state",
                      "encryption_type":"ro.crypto.type"}.items():
        props[key] = adb_command(["-s", device, "shell", "getprop", prop])
    packages = adb_command(["-s", device, "shell", "pm", "list", "packages", "-3"])
    return {"device":device, "properties":props,
            "third_party_packages":sorted(line.replace("package:","",1)
                for line in packages.splitlines() if line.startswith("package:")),
            "scope":"read-only inventory; no settings changed"}

def build_parser():
    parser = argparse.ArgumentParser(prog="ahm-cyberguard",
        description="AHM CyberGuard X: local defensive security diagnostics.",
        epilog="Use only on devices you own or are explicitly authorized to assess. Nmap is restricted to localhost.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {APP_VERSION}")
    sub = parser.add_subparsers(dest="command", required=True)
    for name, help_text in [
        ("system","Show local system information."),
        ("network","Collect passive local network metadata."),
        ("windows-audit","Run read-only Windows security posture checks."),
        ("nmap-localhost","Run the approved Nmap profile against 127.0.0.1 only."),
        ("android-devices","List ADB devices and authorization state."),
        ("tools","Detect optional Nmap, TShark and ADB installations."),
        ("gui","Launch the graphical desktop application.")]:
        sub.add_parser(name, help=help_text)
    file_parser=sub.add_parser("hash",help="Calculate SHA-256 for a file.")
    file_parser.add_argument("file")
    pcap=sub.add_parser("pcap-summary",help="Read up to 100 packets from a selected capture file.")
    pcap.add_argument("file")
    inventory=sub.add_parser("android-inventory",help="Read-only inventory of an explicitly selected ADB device.")
    inventory.add_argument("--device",required=True,help="Exact serial shown by adb devices -l.")
    pair=sub.add_parser("android-pair",help="Pair with Android Wireless debugging using a temporary local code.")
    pair.add_argument("address",help="Pairing address shown on the phone, host:port.")
    connect=sub.add_parser("android-connect",help="Connect to an already paired Android Wireless debugging endpoint.")
    connect.add_argument("address",help="Connection address shown on the phone, host:port.")
    return parser

def main(argv=None):
    args=build_parser().parse_args(argv)
    try:
        if args.command=="system": emit(system_info())
        elif args.command=="network": emit(network_info())
        elif args.command=="windows-audit": emit(windows_audit())
        elif args.command=="hash": emit(hash_file(args.file))
        elif args.command=="nmap-localhost":
            result=nmap_localhost(); emit(result); return result["returncode"]
        elif args.command=="pcap-summary":
            result=pcap_summary(args.file); emit(result); return result["returncode"]
        elif args.command=="android-devices": print(adb_command(["devices","-l"]))
        elif args.command=="android-inventory": emit(android_inventory(args.device))
        elif args.command=="android-pair":
            code=getpass.getpass("Enter the temporary pairing code shown on your phone: ")
            print(adb_command(["pair",args.address,code],timeout=60))
        elif args.command=="android-connect": print(adb_command(["connect",args.address],timeout=30))
        elif args.command=="tools": emit({name:shutil.which(name) for name in ("nmap","tshark","adb")})
        elif args.command=="gui":
            from main import main as gui_main
            gui_main()
        return 0
    except (OSError,ValueError,RuntimeError,subprocess.SubprocessError,json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
