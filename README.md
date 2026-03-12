# Multi-Endpoint API Diagnostic Tool

A scalable Python-based tool designed to monitor and test various REST API endpoints. Built with a focus on Object-Oriented Programming (OOP) principles and reliability.

## Features
- **Object-Oriented Architecture**: Uses a base class for network logic and specialized inherited classes for different APIs (Crypto, Weather).
- **Automated Logging**: Every request, success, and error is recorded in a local log file with precise timestamps.
- **Error Handling**: Implements robust error management for network timeouts and HTTP status errors.
- **Extensible**: Designed to easily add new API endpoints by creating new subclasses.

## Technical Stack
- **OS**: Linux (Ubuntu 24.04)
- **Language**: Python 3.12+
- **Libraries**: `requests`, `datetime`

## Project Structure
- `api.py`: The main application logic containing the class hierarchy.
- `testy_log`: The log file where all diagnostic data is stored.
- `README.md`: Project documentation.

## How to Run
1. Ensure the `requests` library is installed:
   ```bash
   pip install requests --break-system-packages
