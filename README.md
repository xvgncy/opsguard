# 🛡️ OpsGuard

**VPS Operations Toolkit** — harden, monitor, protect, and debug your server. One tool, many commands.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)]()
[![Platform](https://img.shields.io/badge/Platform-Ubuntu%2022.04%2B-orange.svg)]()

---

## ⚡ Quick Install

```bash
curl -sL https://raw.githubusercontent.com/xvgncy/opsguard/main/install.sh | bash
```

## 🛠 Commands

| Command | Description |
|---------|-------------|
| `opsguard harden` | SSH hardening, UFW firewall, fail2ban setup |
| `opsguard audit` | Security scan — open ports, running services, users |
| `opsguard monitor` | Real-time CPU, RAM, disk, network monitoring |
| `opsguard cleanup` | Reclaim disk space, remove old logs and kernels |
| `opsguard backup` | Backup critical configs to GitHub private repo |
| `opsguard health` | System health check with colored output |

## 📊 Current Status

| Metric | Value |
|--------|-------|
| **Version** | v1.2.0 |
| **Tested On** | Ubuntu 22.04/24.04 LTS |
| **Dependencies** | bash, curl, ufw, fail2ban |
| **Last Updated** | July 2026 |

## 🚀 Features

- **Zero-Dependency Core** — Pure bash, only uses system tools
- **One-Command Harden** — SSH key-only auth, UFW enable, fail2ban config
- **Smart Cleanup** — Identifies safe-to-delete files, never removes user data
- **Health Dashboard** — Color-coded system health overview
- **Auto-Backup** — Push configs to private GitHub repo on schedule

## 🔧 Example

```bash
# Harden a fresh VPS
$ opsguard harden
[✓] SSH hardened (key-only, no root login)
[✓] UFW enabled (ports: 22, 80, 443)
[✓] fail2ban active (3 bans in last hour)
[✓] Automatic security updates enabled

# Check system health
$ opsguard health
CPU:  12%  | RAM:  28%
Disk: 58%  | Temp: 45°C
Uptime: 14d 6h | Load: 0.42
```

## 🗺 Roadmap

- [x] SSH hardening and UFW firewall
- [x] System health dashboard
- [x] Disk cleanup and backup
- [ ] Docker security scanning
- [ ] Kernel exploit detection
- [ ] Prometheus metrics export

---

**[Report Bug](https://github.com/xvgncy/opsguard/issues) • [Request Feature](https://github.com/xvgncy/opsguard/issues)**

*MIT License — Secure responsibly.*
