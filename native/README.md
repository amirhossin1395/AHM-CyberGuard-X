# AHM CyberGuard X™ Native Engine

Copyright © 2026 AmirHosseinHajiMoradkhani. Legal and defensive use only.

This directory contains the first native C and C++ components. The C++17 module reports compile-time platform information, architecture, pointer width, and logical processor count. A small C helper compares equal-length byte strings without an early exit on the first differing byte; it is exposed to Python through the C++ C ABI wrapper. This helper is a defensive utility, not a substitute for a reviewed cryptographic library.

## Architecture

- C and C++17 sources are compiled into one shared library: `AhmNative.dll` on Windows.
- Stable C ABI exports: Python calls exported functions using `ctypes`.
- Python remains the application orchestrator and GUI layer.
- The native library is optional. The application must continue to run if it has not been built.

## Build on Windows

Install CMake and a C++17-capable Visual Studio Build Tools workload, then run from the repository root:

```powershell
cmake -S native -B native/build -A x64
cmake --build native/build --config Release
```

The expected output is:

```text
native/build/bin/AhmNative.dll
```

Start the app with:

```powershell
python main.py
```

The Python bridge searches the local build output and the PyInstaller bundle directory.

## Safety and scope

This initial module performs local, read-only diagnostics. It does not scan networks, inspect other processes, change system settings, or elevate privileges. Future native components must preserve the application's authorization boundaries and be independently tested.

## Copyright and third-party notices

AHM CyberGuard X™ is the project's name and claimed mark. The ™ symbol does not imply trademark registration. CMake and the Microsoft C++ toolchain are separate third-party tools and are not bundled by this source file.
