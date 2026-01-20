#!/usr/bin/env python3
import os, sys, socket, subprocess, concurrent.futures
from datetime import datetime

# Dependency check
try:
    import requests
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "requests"])
    import requests

# Colors
G = "\033[92m"; R = "\033[91m"; B = "\033[94m"; Y = "\033[93m"; C = "\033[96m"; RS = "\033[0m"

def banner():
    os.system('clear' if os.name == 'posix' else 'cls')
    # Headline aur Telegram Link
    print(f"{Y}--- TOOL BY AKSHAYTHESPY ---{RS}")
    print(f"{B}🔗 Join Telegram for Updates: https://t.me/AkshayThespy{RS}") 
    print(f"{C}┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓")
    print(f"┃     🚀 PSN v3.3 - PRO AUTO SCANNER         ┃")
    print(f"┃      LOCATION + 1000 PORTS (DIRECT)        ┃")
    print(f"┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{RS}")

def get_geo_info(ip):
    try:
        url = "http://ip-api.com/json/" + str(ip)
        r = requests.get(url, timeout=5)
        data = r.json()
        if data.get('status') == 'success':
            print(f"\n{B}[📍] TARGET LOCATION DETAILS:{RS}")
            print(f"{G} » Country: {data.get('country')}")
            print(f" » City:    {data.get('city')}")
            print(f" » ISP:     {data.get('isp')}{RS}")
        else:
            print(f"\n{R}[!] Location trace failed.{RS}")
    except:
        print(f"\n{R}[!] Geo Trace Error.{RS}")

def scan_port(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.4)
        if s.connect_ex((target, port)) == 0:
            try: service = socket.getservbyport(port)
            except: service = "unknown"
            print(f" {G}[+] Port {port:<5} | OPEN | {service}{RS}", flush=True)
        s.close()
    except: pass

def main():
    while True:
        banner()
        target = input(f"\n{B}[?] Enter Target (IP/Domain) or 'q': {RS}").strip()
        if target.lower() in ['q', 'exit']: break
        if not target: continue

        try:
            ip = socket.gethostbyname(target)
            print(f"\n{Y}[*] Target IP: {ip}{RS}")
            
            # 1. Direct Location Trace
            get_geo_info(ip)
            
            # 2. Direct 1000 Port Scan
            print(f"\n{C}[*] Direct Scanning Top 1000 Ports...{RS}")
            print(f"{Y}{'-'*40}{RS}")
            with concurrent.futures.ThreadPoolExecutor(max_workers=100) as ex:
                ex.map(lambda p: scan_port(ip, p), range(1, 1001))
            
            # 3. Decision Menu
            while True:
                print(f"\n{Y}[ SELECT NEXT ACTION ]{RS}")
                print(f"{C}1.{RS} Scan All 65,535 Ports")
                print(f"{C}2.{RS} Scan a Specific Port")
                print(f"{C}3.{RS} New Target / Exit")
                
                choice = input(f"\n{B}[?] Option: {RS}").strip()
                
                if choice == '1':
                    print(f"\n{C}[*] Full Scan (1-65535) Started...{RS}")
                    with concurrent.futures.ThreadPoolExecutor(max_workers=500) as ex:
                        ex.map(lambda p: scan_port(ip, p), range(1, 65536))
                
                elif choice == '2':
                    p_num = input(f"{B}[?] Enter Port Number: {RS}").strip()
                    if p_num.isdigit():
                        print(f"{Y}[*] Checking Port {p_num}...{RS}")
                        scan_port(ip, int(p_num))
                    else: print(f"{R}[!] Invalid Port.{RS}")
                
                elif choice == '3':
                    break
                else:
                    print(f"{R}[!] Invalid Choice.{RS}")

        except Exception as e:
            print(f"{R}[!] Error: {e}{RS}")
            input("Press Enter...")

if __name__ == "__main__":
    main()
