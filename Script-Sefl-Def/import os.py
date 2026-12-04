import os
import platform
import socket
import subprocess
from datetime import datetime


def run_command(cmd):
    """Safely executes a system command and returns its output."""
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=10,
            shell=isinstance(cmd, str),
        )
        output = result.stdout.strip() or result.stderr.strip()
        return output if output else "No output."
    except Exception as exc:
        return f"Unavailable ({exc})"


def get_system_info():
    """Collects basic host and current user information."""
    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "hostname": socket.gethostname(),
        "os": f"{platform.system()} {platform.release()} ({platform.version()})",
        "architecture": platform.machine(),
        "user": os.environ.get("USERNAME") or os.environ.get("USER") or "Unknown",
    }


def get_network_summary():
    """Retrieves active network connections or listening ports based on the OS."""
    system = platform.system().lower()
    if system == "windows":
        return run_command(["netstat", "-ano"])
    elif system in ("linux", "darwin"):
        # Uses 'ss' if available, falling back to 'netstat'
        if run_command("command -v ss") != "No output.":
            return run_command(["ss", "-tulnp"])
        return run_command(["netstat", "-tuln"])
    return "Unsupported operating system for network summary."


def get_running_processes():
    """Lists running processes in a summarized format."""
    system = platform.system().lower()
    if system == "windows":
        return run_command(["tasklist"])
    elif system in ("linux", "darwin"):
        return run_command(["ps", "-eo", "pid,user,comm,%cpu,%mem", "--sort=-%cpu"])
    return "Unsupported operating system for process summary."


def get_recent_downloads(limit=15):
    """Checks the most recently modified files in the Downloads folder."""
    downloads_path = os.path.join(os.path.expanduser("~"), "Downloads")
    if not os.path.isdir(downloads_path):
        return f"Folder not found: {downloads_path}"

    entries = []
    try:
        for name in os.listdir(downloads_path):
            full_path = os.path.join(downloads_path, name)
            if os.path.isfile(full_path):
                mtime = os.path.getmtime(full_path)
                size_kb = round(os.path.getsize(full_path) / 1024, 1)
                entries.append((mtime, name, size_kb))
    except PermissionError:
        return "Permission denied while reading Downloads."

    entries.sort(key=lambda item: item[0], reverse=True)
    top_entries = entries[:limit]
    if not top_entries:
        return "No files found in Downloads."

    lines = []
    for mtime, name, size_kb in top_entries:
        dt = datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M")
        lines.append(f"[{dt}] {name} ({size_kb} KB)")
    return "\n".join(lines)


def generate_report(output_file="security_audit_report.txt"):
    """Generates a plain-text report with the basic audit findings."""
    sys_info = get_system_info()
    net_info = get_network_summary()
    proc_info = get_running_processes()
    dl_info = get_recent_downloads()

    report_content = [
        "=" * 60,
        "BASIC DEFENSIVE SECURITY DIAGNOSTIC REPORT",
        "=" * 60,
        f"Timestamp    : {sys_info['timestamp']}",
        f"Hostname     : {sys_info['hostname']}",
        f"OS           : {sys_info['os']}",
        f"Architecture : {sys_info['architecture']}",
        f"User         : {sys_info['user']}",
        "",
        "-" * 60,
        "1. NETWORK CONNECTIONS / LISTENING PORTS",
        "-" * 60,
        net_info[:3000],  # Truncates long output to keep the report readable
        "",
        "-" * 60,
        "2. RUNNING PROCESSES (EXCERPT)",
        "-" * 60,
        proc_info[:3000],
        "",
        "-" * 60,
        "3. RECENT FILES IN DOWNLOADS",
        "-" * 60,
        dl_info,
        "=" * 60,
    ]

    final_text = "\n".join(report_content)
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(final_text)

    print(f"Audit completed. Report saved to: {os.path.abspath(output_file)}")


if __name__ == "__main__":
    generate_report()