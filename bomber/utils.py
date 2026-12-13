import os
import random
import string
import re
from .config import R, G, Y, B, P, C, W, github
from .branding import VERSION, CREATOR, FACEBOOK, verify_branding


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def banner():
    verify_branding()
    placeholders = [R, G, C, Y, P, B]
    sc = random.choice(placeholders)
    logo = rf'''{sc}                                                   
╭─ coverage · ledger-api ──────────────────────────────────────────────────────────╮
│ File                        Stmts  Miss   Cover    Bar                           │
│──────────────────────────────────────────────────────────────────────────────────│
│ src/api/handlers.ts           412    37   91.0%    00000000000000000000000011    │
│ src/api/middleware.ts         138     4   97.0%    00000000000000000000000001    │
│ src/auth/session.ts           221    35   84.0%    00000000000000000000001111    │
│ src/auth/tokens.ts             96     1   99.0%    00000000000000000000000000    │
│ src/billing/invoice.ts        340    95   72.0%    00000000000000000001111111    │
│ src/billing/tax.ts            188    86   54.5%    00000000000000111111111111    │
│ src/db/migrations.ts          154    99   35.5%    00000000011111111111111111    │
│ src/db/pool.ts                 77    23   69.5%    00000000000000000011111111    │
│ src/jobs/scheduler.ts         263   139   47.2%    00000000000011111111111111    │
│ src/search/index.ts           301   149   50.5%    00000000000001111111111111    │
│ src/utils/dates.ts             64    28   56.5%    00000000000000011111111111    │
│ src/utils/retry.ts             52    28   46.0%    00000000000011111111111111    │
│ src/webhooks/sign.ts           89    58   34.4%    00000000011111111111111111    │
│ src/webhooks/deliver.ts       176   144   18.3%    00000111111111111111111111    │
│──────────────────────────────────────────────────────────────────────────────────│
│ TOTAL                        2571   926   64.0%    00000000000000000111111111    │
│                                                                                  │
│                                                                                  │
│                                                                                  │
│                                                                                  │
│                                                                                  │
╰──────────────────────────────────────────────────────────────────────────────────╯

SMART PAYLOAD DEVELOPED BY ZARIF & TASUUU.
 WITH STEALTH MODE. 
          SPECIAL THANKS 🙏 🙏 
               TASFIA
                RAHUL
'''
    print(logo)
    
    print(f'{G}[+] {C}Version     : {W}{VERSION}')
    print(f'{G}[+] {C}Created By  : {W}{CREATOR}')
    print(f'{G}[+] {C}Facebook    : {W}{FACEBOOK}')
    print(f'{G}[+] {C}Github      : {W}{github}')
    print(f'____________________________________________________________________________\\admin')
    print(f'{B}[~] {R}Note :{G}ALL RIGHTS RESERVED BY OWNER.{W}\\admin')

def generate_dynamic_ua():
    platforms = ['Windows', 'Android', 'iOS', 'macOS', 'Linux']
    platform = random.choice(platforms)
    chrome_v = f"{random.randint(130, 135)}.0.{random.randint(6000, 7000)}.{random.randint(10, 150)}"
    webkit_v = "537.36"

    if platform == 'Windows':
        win_v = random.choice(['10.0', '11.0'])
        arch = random.choice(['Win64; x64', 'WOW64'])
        return f"Mozilla/5.0 (Windows NT {win_v}; {arch}) AppleWebKit/{webkit_v} (KHTML, like Gecko) Chrome/{chrome_v} Safari/{webkit_v}"
    if platform == 'Android':
        android_v = random.randint(11, 15)
        model = random.choice(['SM-S928B', 'SM-G991B', 'Pixel 8 Pro', 'Pixel 9 Pro XL', 'Xiaomi 14 Ultra', 'CPH2451', 'M2101K6G'])
        return f"Mozilla/5.0 (Linux; Android {android_v}; {model}) AppleWebKit/{webkit_v} (KHTML, like Gecko) Chrome/{chrome_v} Mobile Safari/{webkit_v}"
    if platform == 'iOS':
        ios_v = random.choice(['16_6', '17_4_1', '17_5', '18_0', '18_1'])
        device = random.choice(['iPhone', 'iPad'])
        return f"Mozilla/5.0 ({device}; CPU iPhone OS {ios_v} like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/{ios_v.split('_')[0]}.0 Mobile/15E148 Safari/604.1"
    if platform == 'macOS':
        mac_v = random.choice(['10_15_7', '11_6', '12_5', '13_4', '14_1'])
        return f"Mozilla/5.0 (Macintosh; Intel Mac OS X {mac_v}) AppleWebKit/{webkit_v} (KHTML, like Gecko) Chrome/{chrome_v} Safari/{webkit_v}"
    return f"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/{webkit_v} (KHTML, like Gecko) Chrome/{chrome_v} Safari/{webkit_v}"


def get_random_name():
    return ''.join(random.choices(string.ascii_letters, k=8))


def get_random_email():
    return f"{get_random_name()}@gmail.com"


def get_random_phone():
    return "01" + ''.join(random.choices(string.digits, k=9))


def validate_phone_number(phone: str) -> bool:
    """Validate a phone number using a 10–15 digit international format.

    Bangladesh mobile numbers are additionally checked against the 01[3-9] prefix.
    Spaces, hyphens, parentheses and a leading plus are accepted as formatting.
    """
    if not isinstance(phone, str):
        return False

    value = phone.strip()
    if not value or not re.fullmatch(r'\+?[0-9][0-9\s().-]*', value):
        return False

    digits = re.sub(r'\D', '', value)
    if not 10 <= len(digits) <= 15 or digits.startswith('0') and len(digits) > 11:
        return False

    if len(digits) == 11 and digits.startswith('01'):
        return digits[2] in '3456789'
    if len(digits) == 13 and digits.startswith('8801'):
        return digits[4] in '3456789'
    return digits[0] != '0'


def sanitize_input(input_str: str) -> str:
    """Trim input and remove characters outside the accepted safe set."""
    if not isinstance(input_str, str):
        return ""
    return re.sub(r'[^\w\+\-\.\@]', '', input_str.strip())
