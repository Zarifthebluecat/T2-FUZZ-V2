#!/usr/bin/env python3
"""Command-line entry point for Limbo Bomber V2."""

import os
import sys
import time
import getpass

RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
CYAN = '\033[96m'
MAGENTA = '\033[95m'
WHITE = '\033[97m'
DIM = '\033[2m'
RESET = '\033[0m'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def type_print(text, delay=0.025, end='\n'):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(end)
    sys.stdout.flush()

def boot_animation():
    clear_screen()
    steps = [
        f"{DIM}[*] Initializing stealth kernel modules...{RESET}",
        f"{CYAN}[*] Routing traffic through encrypted tunnel...{RESET}",
        f"{MAGENTA}[*] Bypassing perimeter telemetry...{RESET}",
        f"{GREEN}[+] Secure gatekeeper daemon online.{RESET}"
    ]
    for step in steps:
        type_print(step, delay=0.015)
        time.sleep(0.25)

    spinner = ['|', '/', '-', '\\']
    sys.stdout.write(f"{YELLOW}[~] Decrypting auth vault... {RESET}")
    sys.stdout.flush()
    for i in range(12):
        sys.stdout.write(f"\b{spinner[i % len(spinner)]}")
        sys.stdout.flush()
        time.sleep(0.08)
    print(f"\b{GREEN}DONE{RESET}")
    time.sleep(0.3)

def verify_animation():
    bars = [
        ("Checking key signature", 0.35),
        ("Matching cipher hash", 0.35),
        ("Unlocking payload core", 0.4)
    ]
    print()
    for label, duration in bars:
        sys.stdout.write(f"{CYAN}[>] {label}... {RESET}")
        sys.stdout.flush()
        time.sleep(duration)
        print(f"{GREEN}[OK]{RESET}")

def require_login():
    password = "bigass"
    max_tries = 3
    boot_animation()

    while max_tries > 0:
        clear_screen()
        type_print(f"{RED}╔════════════════════════════════════════════════╗{RESET}", delay=0.004)
        type_print(f"{RED}║{RESET} {YELLOW}     SMART PAYLOAD GATE // RESTRICTED ACCESS NODE     {RESET}{RED}║{RESET}", delay=0.004)
        type_print(f"{RED}╚════════════════════════════════════════════════╝{RESET}", delay=0.004)
        print(f"{DIM}  NODE: 127.0.0.1:8443 | PROTOCOL: TLSv1.3-STEALTH{RESET}")
        print(f"{WHITE}[!] Unauthorized intrusion is logged & traced.{RESET}\n")

        entered = getpass.getpass(f"{CYAN}[?] Root Access Key: {RESET}")

        if entered == password:
            verify_animation()
            type_print(f"\n{GREEN}[+] ACCESS GRANTED. Welcome back, operator.{RESET}", delay=0.02)
            time.sleep(1)
            clear_screen()
            return
        else:
            max_tries -= 1
            print(f"\n{RED}[X] ACCESS DENIED! Invalid key signature.{RESET}")
            print(f"{YELLOW}[!] Intrusion counter: {max_tries} attempt(s) remaining before lockdown.{RESET}")
            time.sleep(1.5)

    clear_screen()
    type_print(f"{RED}[!!!] SECURITY BREACH PROTOCOL TRIGGERED [!!!]{RESET}", delay=0.02)
    print(f"{RED}[-] Session terminated. Connection dropped.{RESET}")
    sys.exit(1)

# --- লগইন চেক চালানো হচ্ছে ---
require_login()

# --- এরপর আপনার মূল main.py-এর কোড চলবে ---

from bomber.menu import main_entry


def main() -> None:
    main_entry()


if __name__ == "__main__":
    main()
