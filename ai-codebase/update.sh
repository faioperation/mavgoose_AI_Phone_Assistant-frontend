#!/bin/bash
set -e  # stop on error

SERVICE_NAME="mavgoose-ai"

echo "🔄 Reloading systemd daemon..."
sudo systemctl daemon-reload

# Restart service
echo "🔁 Restarting service..."
sudo systemctl restart $SERVICE_NAME

# Show status
echo "📊 Checking service status..."
sudo systemctl status $SERVICE_NAME --no-pager

echo "✅ Update completed successfully!"
