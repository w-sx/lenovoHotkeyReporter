# Lenovo Hotkey Reporter

**Lenovo Hotkey Reporter** is an NVDA global plugin designed to trigger vendor-specific hardware accessibility features.

To achieve this, the plugin includes a lightweight subsystem called **LAB (Lenovo Accessibility Bridge)**. LAB spawns a minimal, native background proxy (`Narrator.exe`) that mimics the Windows Narrator process. Built entirely on raw Win32 APIs without a C Runtime (CRT) or Python overhead, it uses a named mutex (`Local\\LenovoNarratorSpoofMutex`) for strict single-instance protection and `Sleep(INFINITE)` to maintain absolute zero CPU usage.

## Features

* **Seamless Integration**: Automatically launches with NVDA and cleans up upon exit.
* **Ultra-Lightweight Bridge**: The bundled proxy is only ~3KB in size with 0% CPU consumption.
* **Single-Instance Protection**: Automatically prevents duplicate background processes from stacking.
* **Task Manager Friendly**: Features a custom embedded process description to avoid confusion with the native system Narrator.

## LAB Folder Structure & Source Code

The plugin includes a `LAB` folder containing the following files:

* **Source Code:**
* `build.bat`: Compilation script for MinGW.
* `Narrator.c`: Pure C source code using Win32 API.
* `version.rc`: Resource script defining the Task Manager process description.

* **Binary & Resource Files:**
* `Narrator.exe`: The compiled native executable.
* `version.res`: The compiled resource object file.

If you have MinGW installed, you can delete the pre-built binary (`Narrator.exe`) and resource (`version.res`) files, and simply double-click `build.bat` to rebuild them from source.
