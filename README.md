Windows Recycle Bin Cleaner (Python)

A lightweight Python system utility that programmatically clears the Windows Recycle Bin silently using the Windows Shell API through Python's ctypes library.

This project demonstrates how Python can interact with low-level Windows system functions to automate routine system maintenance tasks.

Features

Clears the Windows Recycle Bin automatically

Runs silently without confirmation dialogs

No progress UI or system sounds

Uses Windows Shell API (SHEmptyRecycleBinW)

Includes platform validation to ensure Windows-only execution

Handles system return codes for accurate status feedback

Lightweight command-line system utility

Technologies Used

Python

Windows Shell API (Win32)

ctypes library

Command Line Interface (CLI)

Use Case

This script can be used as a small automation tool for routine system cleanup.

For example, you can configure Windows Task Scheduler to run this script automatically at specific intervals (daily, weekly, or at system startup) to keep the Recycle Bin cleared without manual intervention.

This demonstrates a practical approach to system automation using Python.

Project Structure
recycle-bin-cleaner/
│
├── code.py
└── README.md
How to Run

Ensure Python is installed on your system.

Clone the repository.

git clone https://github.com/MuhammadMuneebMubashar/AutoCLRBin.git

Navigate to the project directory.

cd repository-name

Run the script.

python code.py
Example Output
Clearing Windows Recycle Bin...
Recycle Bin cleared successfully.
Automation with Windows Task Scheduler

You can automate this script using Windows Task Scheduler.

Steps:

Open Task Scheduler

Create a New Task

Set a trigger (daily, weekly, startup, etc.)

Add an action → Start a Program

Select the Python executable

Pass the script path as an argument

This allows the system to automatically clear the Recycle Bin at scheduled times.

Learning Purpose

This project demonstrates:

Python system programming

Interaction with Windows APIs

Practical automation scripts

Writing clean and maintainable CLI utilities
