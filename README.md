# 🛡️ OpsGuard

**VPS Operations Toolkit** — harden, monitor, protect, and debug your server. One tool, many commands.

```bash
$ opsguard harden     # Security audit & hardening
$ opsguard cron       # Cron job monitoring
$ opsguard cert       # SSL certificate checker
$ opsguard dead       # Dead man's switch
$ opsguard log        # Error log scanner
```

## Quick Install

```bash
curl -fsSL https://raw.githubusercontent.com/xvgncy/opsguard/main/install.sh | bash
```

Or manually:

```bash
git clone https://github.com/xvgncy/opsguard.git
cd opsguard
pip install -e .
opsguard --version
```

## Commands

### `opsguard harden`
Security audit for your VPS. Checks SSH config, firewall, fail2ban, auto-updates, and open ports.

```
🔐 OpsGuard :: HARDEN

  SSH Configuration:
    ✅ PasswordAuthentication no
    ✅ PermitRootLogin no
  Firewall (UFW): ✅ Active
  fail2ban: ✅ Installed
  Security Score: [████████░░] 80%
```

### `opsguard cron`
Monitor cron job execution and daemon health.

```bash
$ opsguard cron --list    # Show all active cron jobs
$ opsguard cron --health  # Check cron daemon status
```

### `opsguard cert`
SSL certificate expiration monitoring.

```bash
$ opsguard cert check -d example.com
$ opsguard cert check     # Auto-detect nginx domains
```

### `opsguard dead`
Dead man's switch — alert when your server goes silent.

```bash
$ opsguard dead start --interval 6 --grace 2
$ opsguard dead ping    # Call this via cron every 6h
$ opsguard dead status
```

### `opsguard log`
Scan server logs for errors and warnings.

```bash
$ opsguard log /var/log/syslog /var/log/auth.log
$ opsguard log --top 5 --last 200
```

## Requirements

- Python 3.8+
- Linux (tested on Ubuntu)

## License

MIT
