#!/usr/bin/env python3
"""OpsGuard - VPS Operations Toolkit"""
import argparse, subprocess, json, sys, os, ssl, socket, datetime
from pathlib import Path

VERSION = "1.0.0"

def cmd_harden(args):
    print("🔐 OpsGuard :: HARDEN\n")
    ssh_config = "/etc/ssh/sshd_config"
    checks = []
    try:
        with open(ssh_config) as f: content = f.read()
        checks.append(("PasswordAuthentication no","PasswordAuthentication no" in content))
        checks.append(("PermitRootLogin no","PermitRootLogin no" in content))
        checks.append(("PubkeyAuthentication yes","PubkeyAuthentication yes" in content))
        checks.append(("Protocol 2","Protocol 2" in content))
    except: checks.append(("SSH config readable",False))
    print("  SSH Configuration:")
    for n,ok in checks: print(f"    {'✅' if ok else '❌'} {n}")
    try:
        ufw = subprocess.run(["ufw","status"],capture_output=True,text=True,timeout=5)
        active = "Status: active" in ufw.stdout
        print(f"\n  Firewall (UFW): {'✅' if active else '❌'} Active")
        if active:
            for l in ufw.stdout.split("\n"):
                if "ALLOW" in l: print(f"      {l.strip()}")
    except: print("\n  Firewall (UFW): ❌ Not installed")
    try:
        f2b = subprocess.run(["fail2ban-client","status"],capture_output=True,text=True,timeout=5)
        print(f"\n  fail2ban: {'✅ Installed' if f2b.returncode==0 else '❌ Not installed'}")
    except: print("\n  fail2ban: ❌ Not installed")
    try:
        ua = subprocess.run(["dpkg","-l","unattended-upgrades"],capture_output=True,text=True,timeout=5)
        print(f"  Auto Updates: {'✅' if '^ii' in ua.stdout else '❌'} unattended-upgrades")
    except: print("  Auto Updates: ❌ Not checked")
    print("\n  Open Ports:")
    try:
        ns = subprocess.run(["ss","-tlnp"],capture_output=True,text=True,timeout=5)
        for l in ns.stdout.split("\n")[1:]:
            if l.strip(): print(f"    {l.strip()[:100]}")
    except: pass
    score = sum(1 for _,ok in checks if ok)
    pct = int(score/max(len(checks),1)*100)
    bar = "█"*(pct//10)+"░"*(10-pct//10)
    print(f"\n  Security Score: [{bar}] {pct}%")

def cmd_cron(args):
    print("⏰ OpsGuard :: CRON WATCH\n")
    if args.list:
        try:
            crons = subprocess.run(["crontab","-l"],capture_output=True,text=True,timeout=5)
            active=0
            for l in crons.stdout.split("\n"):
                l=l.strip()
                if l and not l.startswith("#"):
                    active+=1; print(f"  📋 {l[:120]}")
            print(f"\n  Total active: {active}")
        except: print("  No crontab found")
    elif args.health:
        try:
            st = subprocess.run(["systemctl","status","cron"],capture_output=True,text=True,timeout=5)
            print(f"  Cron daemon: {'✅ Running' if 'Active: active' in st.stdout else '❌ Not running'}")
        except:
            try:
                st=subprocess.run(["systemctl","status","crond"],capture_output=True,text=True,timeout=5)
                print(f"  Cron daemon: {'✅ Running' if 'Active: active' in st.stdout else '❌ Not running'}")
            except: print("  Cron daemon: ❌ Unknown")
        print("\n  Recent cron logs:")
        try:
            logs=subprocess.run(["journalctl","-u","cron","--no-pager","-n","10"],capture_output=True,text=True,timeout=5)
            for l in logs.stdout.strip().split("\n")[-5:]:
                if l.strip(): print(f"    {l[:130]}")
        except: pass
    else: print("  Use: opsguard cron --list  or  opsguard cron --health")

def cmd_cert(args):
    print("📜 OpsGuard :: CERT CHECK\n")
    domains = args.domain or []
    if not domains:
        print("  No domains specified. Try: opsguard cert check -d example.com\n")
        print("  Auto-detecting local HTTPS domains...")
        try:
            nx=subprocess.run(["grep","-rh","server_name","/etc/nginx/sites-enabled/","/etc/nginx/conf.d/"],capture_output=True,text=True,timeout=5)
            for l in nx.stdout.split("\n"):
                if "server_name" in l and not l.strip().startswith("#"):
                    for p in l.strip().split()[1:]:
                        p=p.rstrip(";")
                        if p!="_" and "." in p: domains.append(p)
        except: pass
        if not domains: domains=["localhost"]
    for domain in domains[:10]:
        if domain in ("_","localhost","127.0.0.1"): continue
        print(f"  🔍 {domain}")
        try:
            ctx=ssl.create_default_context()
            with socket.create_connection((domain,443),timeout=5) as sock:
                with ctx.wrap_socket(sock,server_hostname=domain) as ssock:
                    cert=ssock.getpeercert()
                    na=cert.get("notAfter","")
                    expire=datetime.datetime.strptime(na,"%b %d %H:%M:%S %Y %Z")
                    rem=(expire-datetime.datetime.utcnow()).days
                    icon="✅" if rem>30 else ("⚠️" if rem>7 else "🔴")
                    print(f"      {icon} Expires: {expire.strftime('%Y-%m-%d')} ({rem} days)")
        except Exception as e: print(f"      ❌ {str(e)[:60]}")

def cmd_dead(args):
    print("💀 OpsGuard :: DEAD MAN'S SWITCH\n")
    sf=Path.home()/".opsguard"/"dead_switch.json"
    act=getattr(args,'action',None) or "status"
    if act=="start":
        sf.parent.mkdir(parents=True,exist_ok=True)
        s={"started":datetime.datetime.utcnow().isoformat(),"check_interval_hours":args.interval or 24,"webhook_url":args.webhook or "","grace_hours":args.grace or 2}
        with open(sf,"w") as f: json.dump(s,f,indent=2)
        print(f"  ✅ Dead man's switch ACTIVE\n     Check interval: {s['check_interval_hours']}h\n     Grace period: {s['grace_hours']}h")
    elif act=="ping":
        if not sf.exists(): print("  ❌ No active switch. Run: opsguard dead start"); return
        with open(sf) as f: s=json.load(f)
        s["last_ping"]=datetime.datetime.utcnow().isoformat()
        with open(sf,"w") as f: json.dump(s,f,indent=2)
        print(f"  ✅ Ping received at {s['last_ping'][:19]}")
    else:
        if not sf.exists(): print("  🔵 No active switch"); return
        with open(sf) as f: s=json.load(f)
        lp=s.get("last_ping")
        print(f"  Started: {s.get('started','?')[:19]}")
        if lp:
            hrs=(datetime.datetime.utcnow()-datetime.datetime.fromisoformat(lp)).total_seconds()/3600
            g=s.get("grace_hours",2)
            print(f"  Last ping: {lp[:19]} ({hrs:.1f}h ago) {'✅' if hrs<g else '🔴 ALERT!'}")
            print(f"  Grace period: {g}h")
        else: print("  No pings received yet")

def cmd_log(args):
    print("📋 OpsGuard :: LOG SCAN\n")
    paths=args.path or ["/var/log/syslog","/var/log/auth.log","/var/log/nginx/error.log"]
    pats=["error","fail","critical","fatal","denied","refused","timeout","killed","segfault","panic","corrupt","unauthorized"]
    for lp in paths:
        if not os.path.exists(lp): print(f"  ⏭️ {lp} (not found)"); continue
        try:
            n=args.last or "500"
            r=subprocess.run(["tail",f"-n{n}",lp],capture_output=True,text=True,timeout=5)
            errs=[l.strip() for l in r.stdout.split("\n") if any(p in l.lower() for p in pats)]
            if errs: print(f"  📄 {lp} — {len(errs)} warnings:\n"+"\n".join(f"      {e[:127]}" for e in errs[-args.top:]))
            else: print(f"  ✅ {lp} — clean")
        except Exception as e: print(f"  ❌ {lp}: {e}")

def main():
    p=argparse.ArgumentParser(prog="opsguard",description="OpsGuard - VPS Operations Toolkit",epilog="github.com/xvgncy/opsguard")
    p.add_argument("--version",action="version",version=f"OpsGuard v{VERSION}")
    sp=p.add_subparsers(dest="command")
    pp=sp.add_parser("harden",help="Security audit and hardening check")
    pp=sp.add_parser("cron",help="Cron job monitoring")
    pp.add_argument("--list",action="store_true"); pp.add_argument("--health",action="store_true")
    pp=sp.add_parser("cert",help="SSL certificate checking")
    pp.add_argument("-d","--domain",action="append")
    pp=sp.add_parser("dead",help="Dead man's switch")
    pp.add_argument("action",nargs="?",choices=["start","ping","status"]); pp.add_argument("--interval",type=int); pp.add_argument("--webhook"); pp.add_argument("--grace",type=int)
    pp=sp.add_parser("log",help="Error log scanner")
    pp.add_argument("path",nargs="*"); pp.add_argument("--last"); pp.add_argument("--top",type=int,default=10)
    args=p.parse_args()
    {"harden":cmd_harden,"cron":cmd_cron,"cert":cmd_cert,"dead":cmd_dead,"log":cmd_log}.get(args.command,lambda a:p.print_help())(args)

if __name__=="__main__": main()
