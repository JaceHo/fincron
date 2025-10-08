#!/bin/bash
# Fincron Installation Script

set -e

SOURCE_DIR="$(pwd)"
INSTALL_DIR="/opt/fincron"
SERVICE_DIR="/etc/systemd/system"

echo "=== Fincron Financial Cron Installation ==="

# Check if running as root for systemd installation
if [[ $EUID -ne 0 ]]; then
   echo "This script needs to be run with sudo for systemd installation"
   echo "Run: sudo ./install.sh"
   exit 1
fi

echo "Installing fincron from $SOURCE_DIR to $INSTALL_DIR"

# Check source directory exists
if [ ! -d "$SOURCE_DIR" ]; then
    echo "Error: fincron source directory not found at $SOURCE_DIR"
    exit 1
fi

# Create installation directory
echo "Creating installation directory..."
mkdir -p "$INSTALL_DIR"

# Copy files
echo "Installing fincron files..."
cp -r "$SOURCE_DIR/bin" "$INSTALL_DIR/"
cp -r "$SOURCE_DIR/systemd" "$INSTALL_DIR/"
cp "$SOURCE_DIR/requirements.txt" "$INSTALL_DIR/"
cp "$SOURCE_DIR/README.md" "$INSTALL_DIR/"
cp "$SOURCE_DIR/CONTRIBUTING.md" "$INSTALL_DIR/"
cp "$SOURCE_DIR/LICENSE" "$INSTALL_DIR/"

# Create fincron user if it doesn't exist
if ! id "fincron" &>/dev/null; then
    echo "Creating fincron user..."
    useradd -r -s /bin/false -d "$INSTALL_DIR" fincron
fi

# Set ownership
echo "Setting file ownership..."
chown -R fincron:fincron "$INSTALL_DIR"

# Install Python dependencies
echo "Installing Python dependencies..."
cd "$INSTALL_DIR"
pip install -r requirements.txt

# Make scripts executable
echo "Making scripts executable..."
chmod +x bin/is_trading_day.py
chmod +x bin/execute_trading_tasks.sh

# Install systemd files
echo "Installing systemd services..."
cp "$INSTALL_DIR/systemd/trading-task.service" "$SERVICE_DIR/"
cp "$INSTALL_DIR/systemd/trading-task.timer" "$SERVICE_DIR/"

# Reload systemd
echo "Reloading systemd daemon..."
systemctl daemon-reload

# Enable and start timer
echo "Enabling and starting trading task timer..."
systemctl enable trading-task.timer
systemctl start trading-task.timer

# Show status
echo ""
echo "=== Installation Complete ==="
echo "Timer status:"
systemctl status trading-task.timer --no-pager

echo ""
echo "Next scheduled runs:"
systemctl list-timers trading-task.timer --no-pager

echo ""
echo "=== Quick Test Commands ==="
echo "Test trading day checker:"
echo "  cd $INSTALL_DIR && sudo -u fincron ./bin/is_trading_day.py"
echo ""
echo "View logs:"
echo "  journalctl -u trading-task.service -f"
echo ""
echo "Check timer status:"
echo "  systemctl status trading-task.timer"
echo ""
echo "Check as fincron user:"
echo "  sudo -u fincron /opt/fincron/bin/is_trading_day.py"

echo ""
echo "Fincron is now installed and running!"