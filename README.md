# Fincron - Financial Cron System

> "A system that can run every day is a good system."

A sophisticated task scheduling system that handles financial trading calendars with proper holiday detection for Chinese markets, built on the Unix philosophy of reliability and simplicity.

## Philosophy

This timeless principle from Unix pioneers like Ken Thompson, Dennis Ritchie, and Rob Pike captures the essence of reliable system design. In financial trading, reliability isn't just a virtue—it's a necessity.

Fincron embodies this philosophy through:
- **Simplicity**: Single responsibility - check if today is a trading day
- **Reliability**: Systemd timers with comprehensive holiday detection
- **Transparency**: Clear exit codes and open source code
- **Consistency**: Same predictable behavior every trading day

## Overview

Fincron uses systemd timers combined with professional financial calendar libraries to execute trading tasks only on actual trading days, automatically excluding weekends and market holidays.

## Quick Start

```bash
# Clone and install
cd fincron
sudo ./install.sh

# Test if today is a trading day
sudo -u fincron /opt/fincron/bin/is_trading_day.py

# View your scheduled tasks
systemctl list-timers trading-task.timer
```

## Directory Structure

```
fincron/
├── bin/                    # Executable scripts
│   ├── is_trading_day.py   # Main trading day checker
│   └── execute_trading_tasks.sh # Your trading tasks
├── systemd/                # Systemd configuration
│   ├── trading-task.service
│   └── trading-task.timer
├── CONTRIBUTING.md         # Contribution guidelines
├── LICENSE                 # CC0 Public Domain
├── install.sh              # Installation script
└── requirements.txt        # Python dependencies
```

## Features

- ✅ **Accurate Chinese Trading Calendar**: Uses professional exchange_calendars library
- ✅ **Multiple Exchange Support**: Shanghai (XSHG), Shenzhen (XSES) - same mainland holidays, Hong Kong (XHKG) - different holidays
- ✅ **Holiday Detection**: Automatically excludes all Chinese market holidays
- ✅ **Weekend Detection**: Automatically skips weekends
- ✅ **Year-Agnostic**: Works for any year without hardcoded dates
- ✅ **Systemd Integration**: Professional timer management with logging
- ✅ **Fallback Protection**: Works even if external library fails
- ✅ **Open Source**: CC0 Public Domain - truly free software

## Installation

### Automatic Installation
```bash
cd /home/jace/tmp/fincron
sudo ./install.sh
```

### Manual Installation
```bash
# Create installation directory
sudo mkdir -p /opt/fincron

# Copy files
sudo cp -r bin systemd requirements.txt README.md CONTRIBUTING.md LICENSE /opt/fincron/

# Create fincron user
sudo useradd -r -s /bin/false -d /opt/fincron fincron

# Set ownership
sudo chown -R fincron:fincron /opt/fincron

# Install dependencies
cd /opt/fincron
sudo pip install -r requirements.txt

# Make scripts executable
sudo chmod +x bin/is_trading_day.py
sudo chmod +x bin/execute_trading_tasks.sh

# Install systemd services
sudo cp systemd/trading-task.service /etc/systemd/system/
sudo cp systemd/trading-task.timer /etc/systemd/system/
sudo systemctl daemon-reload

# Enable and start timer
sudo systemctl enable trading-task.timer
sudo systemctl start trading-task.timer
```

## Usage

### Exchange Selection
```bash
# Shanghai Stock Exchange (default - mainland Chinese holidays)
CHINA_EXCHANGE=XSHG sudo -u fincron /opt/fincron/bin/is_trading_day.py

# Shenzhen Stock Exchange (same holidays as Shanghai)
CHINA_EXCHANGE=XSES sudo -u fincron /opt/fincron/bin/is_trading_day.py

# Hong Kong Stock Exchange (different holidays)
CHINA_EXCHANGE=XHKG sudo -u fincron /opt/fincron/bin/is_trading_day.py
```

### Return Codes
- **Exit 0**: Trading day - execute your tasks
- **Exit 1**: Non-trading day (weekend or holiday)

### Systemd Management
```bash
# Check timer status
systemctl status trading-task.timer

# List all timers
systemctl list-timers

# View logs
journalctl -u trading-task.service

# Run manually
systemctl start trading-task.service
```

## Configuration

### Timer Schedule
Default configuration runs on weekdays at market hours:
- **Weekdays 9:30 AM**: Market opening tasks
- **Weekdays 4:00 PM**: Market closing tasks

Edit `systemd/trading-task.timer` to customize:
```ini
[Timer]
OnCalendar=Mon..Fri *-*-* 09:30:00
OnCalendar=Mon..Fri *-*-* 16:00:00
```

### Custom Trading Tasks
Edit `bin/execute_trading_tasks.sh`:
```bash
#!/bin/bash
echo "=== Starting Trading Tasks $(date) ==="

# Add your trading tasks here
# python market_analysis.py
# python download_stocks.py
# python trading_algorithm.py

echo "=== Trading Tasks Completed $(date) ==="
```

## Contributing

We welcome contributions that uphold the principles of reliability and simplicity. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

**The Daily Test**: Every contribution must help the system run reliably every trading day.

## Monitoring

```bash
# Check recent executions
journalctl -u trading-task.service --since "1 hour ago"

# Monitor timer
watch systemctl list-timers

# Check if today is trading day
sudo -u fincron /opt/fincron/bin/is_trading_day.py && echo "Today is trading day" || echo "Today is not trading day"
```

## Troubleshooting

1. **Permission Issues**: Ensure scripts are executable
2. **Library Issues**: Install requirements with `pip install -r requirements.txt`
3. **Path Issues**: Check that all paths in systemd files are correct
4. **Calendar Issues**: Both XSHG and XSES have the same mainland Chinese holidays. Use XHKG only for Hong Kong trading.

## License

This project is dedicated to the public domain under the [CC0 license](LICENSE).

---

*"A system that can run every day is a good system."* - Unix Philosophy