
# SSH Honeypot

A lightweight Python-based SSH honeypot designed to simulate an SSH authentication service, capture authentication metadata, and record connection activity for cybersecurity monitoring and analysis.

## Features

- Simulated SSH server using Paramiko
- Custom SSH authentication handler
- Connection source IP logging
- Attempted username collection
- UTC timestamp recording
- Authentication rejection
- Concurrent connection handling
- Configurable listening address and port
- Security event logging

## Technology Stack

- Python 3
- Paramiko
- Socket Programming
- Python Threading
- Python Logging

## Project Structure

```text
ssh-honeypot/
├── honeypot.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
├── logs/
└── tests/
```

## Requirements

- Python 3
- pip
- OpenSSH client
- Paramiko

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd ssh-honeypot
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## SSH Host Key Generation

Generate an RSA host key:

```bash
ssh-keygen -t rsa -b 3072 -f server.key -N ""
```

The private host key is excluded from Git tracking.

## Configuration

Edit `config.py` to configure:

- HOST: Listening address
- PORT: SSH listening port
- HOST_KEY_FILE: SSH host key location
- LOG_FILE: Security event log location
- MAX_CONNECTIONS: Socket backlog size

## Usage

Start the honeypot:

```bash
python honeypot.py
```

Connect using an SSH client:

```bash
ssh testuser@127.0.0.1 -p 2222
```

Authentication attempts are recorded and rejected.

## Event Logging

Security events include:

- Source IP address
- Attempted username
- UTC timestamp
- Authentication result

Submitted passwords are never stored.

## Security Considerations

- The initial configuration listens on localhost only.
- Authentication is always rejected.
- Submitted passwords are not retained.
- Private SSH host keys and local logs are excluded
  from version control.
- This project is intended for controlled testing
  and educational purposes.

## Project Status

Version 1.0 - Basic SSH Honeypot Implementation

Planned improvements:

- SQLite-based event storage
- Brute-force attempt detection
- Security event analysis
- Monitoring dashboard

## Disclaimer

This project is developed for educational and defensive
cybersecurity research purposes.

Run the honeypot only in environments you own or are
authorized to monitor.
