# Log Analyzer & Brute Force Detection Tool

# Project Overview
This project is a Python-based security tool that analyzes authentication logs and detects potential brute force login attempts based on repeated failed login entries.

# Features
- Parses system authentication logs
- Detects repeated failed login attempts
- Identifies suspicious IP addresses
- Generates alert output based on configurable threshold
- Uses regular expressions for IP extraction

# Technologies Used
- Python 3
- Regex
- File Handling
- Dictionary Data Structures

# How It Works
The script scans a log file (`sample_logs.txt`) and counts failed login attempts per IP address.  
If the number of failed attempts exceeds a defined threshold (default: 3), the script flags the IP as suspicious.

# How to Run
1. Make sure Python 3 is installed
2. Open terminal inside project folder
3. Run:

   python3 analyzer.py

# Learning Outcome
- Understanding log parsing
- Detecting brute force attack patterns
- Basic SOC alert logic implementation