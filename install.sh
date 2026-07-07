#!/usr/bin/env bash
set -e
echo "🛡️ Installing OpsGuard..."
if ! command -v python3 &>/dev/null; then
    echo "❌ Python 3 required. Install with: sudo apt install python3 python3-pip"
    exit 1
fi
rm -rf /tmp/opsguard-install 2>/dev/null
git clone https://github.com/xvgncy/opsguard.git /tmp/opsguard-install
cd /tmp/opsguard-install
sudo pip3 install -e . 2>/dev/null || pip3 install --user -e .
echo ""
echo "✅ OpsGuard installed!"
echo "  Try: opsguard --version"
echo "       opsguard harden"
