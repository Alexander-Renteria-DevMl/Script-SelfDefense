# Basic Defensive Security Audit (`basic_sec_audit.py`)

A lightweight, cross-platform Python script designed for introductory defensive security diagnostics and local system posture checks. 

It requires **zero external dependencies** (using only Python's standard library) and runs safely in read-only mode to collect key system, network, process, and recent file indicators into a plain-text report.

## Features

* **System & User Context:** Captures hostname, OS version, architecture, current user, and execution timestamp.
* **Network & Port Visibility:** Lists active connections and listening ports using native OS utilities (`netstat` on Windows; `ss` or `netstat` on Linux/macOS).
* **Process Monitoring:** Extracts running processes (sorted by CPU usage on Unix-like systems) to help spot unexpected tasks.
* **Recent Downloads Inspection:** Lists the 15 most recently modified files in the user's `Downloads` directory along with file sizes and timestamps.
* **Automated Reporting:** Outputs a clean, structured diagnostic file (`security_audit_report.txt`).

## Prerequisites

* **Python 3.6+**
* Supported Operating Systems: Windows, Linux, or macOS.

## Usage

1. Clone this repository or download `basic_sec_audit.py`:
   ```bash
   git clone [https://github.com/your-username/basic-sec-audit.git](https://github.com/your-username/basic-sec-audit.git)
   cd basic-sec-audit
