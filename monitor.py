"""System Health Snapshot.

Prints disk space, folder size and the largest files, then adds a one-line
summary to health_log.txt. Uses only the Python standard library.
"""

import os
import shutil
from datetime import datetime

LOG_FILE = "health_log.txt"


def disk_usage(path):
    """Return (total, used, free) space in GB for the drive holding path."""
    usage = shutil.disk_usage(path)
    bytes_per_gb = 1024 ** 3
    total = usage.total / bytes_per_gb
    used = usage.used / bytes_per_gb
    free = usage.free / bytes_per_gb
    return total, used, free


def folder_size(path):
    """Return the total size in bytes of all files inside path."""
    total = 0
    for root, folders, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root, name)
            # Skip shortcuts (symbolic links) so files are not counted twice
            if os.path.islink(filepath):
                continue
            try:
                total += os.path.getsize(filepath)
            except OSError:  # includes PermissionError
                continue
    return total


def largest_files(path, n):
    """Return the n biggest files as (size, filepath) tuples, largest first."""
    all_files = []
    for root, folders, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root, name)
            if os.path.islink(filepath):
                continue
            try:
                size = os.path.getsize(filepath)
            except OSError:
                continue
            all_files.append((size, filepath))
    all_files.sort(reverse=True)
    return all_files[:n]


def human_size(num_bytes):
    """Turn a number of bytes into readable text, e.g. 5242880 -> '5.0 MB'."""
    size = float(num_bytes)
    for unit in ["B", "KB", "MB", "GB"]:
        if size < 1024:
            return f"{size:.1f} {unit}"
        size = size / 1024
    return f"{size:.1f} TB"


def count_extensions(path):
    """Stretch goal: return a dictionary of {extension: number of files}."""
    counts = {}
    for root, folders, files in os.walk(path):
        for name in files:
            extension = os.path.splitext(name)[1].lower()
            if extension == "":
                extension = "(no extension)"
            counts[extension] = counts.get(extension, 0) + 1
    return counts


def write_log(line):
    """Add one line to the end of the log file, keeping the old lines."""
    with open(LOG_FILE, "a", encoding="utf-8") as log:
        log.write(line + "\n")


def main():
    folder = input("Folder to scan (press Enter for current folder): ")
    # Remove extra spaces and the quotes added by "Copy as path" on Windows
    folder = folder.strip().strip('"').strip("'")
    if folder == "":
        folder = "."
    folder = os.path.abspath(os.path.expanduser(folder))  # expands ~

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if not os.path.isdir(folder):
        print(f"\nSorry, I could not find a folder called: {folder}")
        print("Please check the spelling and run the script again.")
        write_log(f"{timestamp} | folder not found: {folder}")
        return

    print("\nScanning, please wait...")
    total, used, free = disk_usage(folder)
    free_percent = free / total * 100
    size = folder_size(folder)
    top_files = largest_files(folder, 5)
    extensions = count_extensions(folder)

    print("\n" + "=" * 50)
    print("SYSTEM HEALTH REPORT")
    print("=" * 50)
    print(f"Time   : {timestamp}")
    print(f"Folder : {folder}")

    print("\n--- Disk Space ---")
    print(f"Total : {total:.1f} GB")
    print(f"Used  : {used:.1f} GB")
    print(f"Free  : {free:.1f} GB ({free_percent:.1f}%)")

    print("\n--- Folder Size ---")
    print(human_size(size))

    print("\n--- Top 5 Largest Files ---")
    if not top_files:
        print("No files found.")
    for number, (file_size, filepath) in enumerate(top_files, start=1):
        print(f"{number}. {human_size(file_size):>10}  {filepath}")

    print("\n--- Files by Extension ---")
    if not extensions:
        print("No files found.")
    for extension, count in sorted(extensions.items(),
                                   key=lambda item: item[1], reverse=True):
        print(f"{extension:<15} {count}")
    print("=" * 50)

    write_log(f"{timestamp} | free disk: {free_percent:.1f}% "
              f"| folder size: {human_size(size)} | folder: {folder}")
    print(f"Summary added to {LOG_FILE}")


if __name__ == "__main__":
    main()
