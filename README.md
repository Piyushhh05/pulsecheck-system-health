# PulseCheck: System Health Snapshot

A small Python script that prints a quick health report of your computer and keeps a log of each run.

## Features
- Total, used and free disk space
- Total size of a chosen folder
- Top 5 largest files
- File count by extension
- Readable sizes (KB, MB, GB)
- A one-line summary added to `health_log.txt` on every run
- A friendly message if the folder does not exist

## Requirements
Python 3.6 or newer. No packages to install.

## How to run
```
python monitor.py
```
Type the folder you want to scan (for example `~/Downloads`), or press Enter to scan the current folder.

The log file is created in the folder you run the command from.

## What I practised
- The `os`, `shutil` and `datetime` modules
- Walking through folders with `os.walk`
- Writing functions with parameters and return values
- Appending to a file

## Internship

This project was built during the remote [Python internship](https://www.skill-me-intern.in/internships/python?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe Python internship](https://img.shields.io/static/v1?label=SkillMe&message=Python%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=4402)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=4402
