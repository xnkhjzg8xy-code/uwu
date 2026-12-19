import random
import string
import requests
import re
import time
import json
import base64
import urllib.parse
import os
import uuid
import binascii
import secrets
from user_agent import generate_user_agent
import SignerPy
from hsopyt import Gorgon, Ladon, Argus, md5
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization


USER_AGENT = "com.zhiliaoapp.musically/2022806050 (Linux; U; Android 13; ar; SM-A035F; Build/TP1A.220624.014; Cronet/TTNetVersion:d23bd114 2023-01-13 QuicVersion:5f23035d 2022-11-23)"

deyce = r"dvs.txt"
try:
    with open(deyce,'r') as d:
        deveces = d.read().splitlines()
    print(f"[*] Loaded {len(deveces)} devices")
except FileNotFoundError:
    print(f"[-] File not found: {deyce}")
    deveces = []
except Exception as e:
    print(f"[-] Error reading file: {e}")
    deveces = []

def random_string(length=12):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

def random_digits(length=16):
    return ''.join(random.choices(string.digits, k=length))

def random_from_list(lst):
    return random.choice(lst)

def random_version(major=1, minor=28, patch=0):
    return f"{random.randint(0, 3)}.{random.randint(0, 40)}.{random.randint(0, 20)}"

def random_screen():
    return random.randint(800, 3840), random.randint(600, 2160)

def random_locale():
    return random.choice(['en-US', 'en-GB', 'fr-FR', 'de-DE', 'es-ES', 'ar-SA', 'tr-TR', 'ru-RU'])

def random_region():
    return random.choice(['us', 'gb', 'fr', 'de', 'iq', 'sa', 'ae', 'tr', 'ru'])

def random_timezone():
    tz = ['Asia/Baghdad', 'Europe/London', 'America/New_York', 'Europe/Paris', 'Asia/Tokyo', 'Australia/Sydney']
    return random.choice(tz)

def get_device_from_file():
    if not deveces:
        return {
            'iid': str(random.randint(7400000000000000000, 7499999999999999999)),
            'device_id': str(random.randint(7400000000000000000, 7499999999999999999)),
            'device_type': 'SM-A035F',
            'device_brand': 'samsung',
            'cdid': str(uuid.uuid4()),
            'openudid': str(binascii.hexlify(os.urandom(8)).decode()),
            'ts': str(int(time.time()))
        }
    device = random.choice(deveces).split(':')
    return {
        'iid': device[0],
        'device_id': device[1],
        'device_type': device[2],
        'device_brand': device[3],
        'cdid': device[4],
        'openudid': device[5],
        'ts': device[6] if len(device) > 6 else str(int(time.time()))
    }

def get_dev(device_info):
    os_version = f"{random.randint(7, 33)}.{random.randint(0, 9)}.{random.randint(0, 9)}"
    _rtickets = str(int(time.time() * 1000) * -1)
    device_array = {
        'iid': device_info['iid'],
        'device_id': device_info['device_id'],
        'device_type': device_info['device_type'],
        'device_brand': device_info['device_brand'],
        'os_version': os_version,
        'cdid': device_info['cdid'],
        'openudid': device_info['openudid'],
        "ts": device_info['ts'],
        "_rticket": _rtickets
    }
    return device_array

def get_base_params(device_info):
    current_time = int(time.time())
    return {
        'request_tag_from': "h5",
        'device_platform': "android",
        'os': "android",
        'ssmix': "a",
        '_rticket': str(current_time * 1000 + random.randint(100, 999)),
        'cdid': device_info['cdid'],
        'channel': "googleplay",
        'aid': "1233",
        'app_name': "musical_ly",
        'version_code': "280605",
        'version_name': "28.6.5",
        'manifest_version_code': "2022806050",
        'update_version_code': "2022806050",
        'ab_version': "28.6.5",
        'resolution': f"{random.randint(720, 1080)}*{random.randint(1280, 2400)}",
        'dpi': str(random.randint(300, 480)),
        'device_type': device_info['device_type'],
        'device_brand': device_info['device_brand'],
        'language': "ar",
        'os_api': str(random.randint(29, 34)),
        'os_version': str(random.randint(10, 14)),
        'ac': "wifi",
        'is_pad': str(random.randint(0, 1)),
        'app_type': "normal",
        'sys_region': random.choice(['AE', 'SA', 'IQ', 'EG', 'JO']),
        'last_install_time': str(current_time - random.randint(1000, 100000)),
        'timezone_name': random.choice(['Asia/Riyadh', 'Asia/Dubai', 'Asia/Baghdad', 'Asia/Amman']),
        'app_language': random.choice(['ar', 'en']),
        'timezone_offset': str(random.randint(10800, 14400)),
        'host_abi': "arm64-v8a",
        'locale': random.choice(['ar', 'en']),
        'ac2': random.choice(['wifi', 'wifi5g', '4g']),
        'uoo': str(random.randint(0, 1)),
        'op_region': random.choice(['AE', 'SA', 'IQ']),
        'build_number': "28.6.5",
        'region': random.choice(['AE', 'SA', 'IQ']),
        'ts': str(current_time),
        'iid': device_info['iid'],
        'device_id': device_info['device_id'],
        'openudid': device_info['openudid'],
        'support_webview': "1",
        'cronet_version': "d23bd114_2023-01-13",
        'ttnet_version': "4.1.120.12-tiktok",
        'use_store_region_cookie': "1",
        'app_version': "28.6.5",
    }

def sign(params: str, payload: str or None = None, sec_device_id: str = '', cookie: str or None = None, aid: int = 1233, license_id: int = 1611921764, sdk_version_str: str = 'v05.00.06-ov-android', sdk_version: int = 167775296, platform: int = 0, unix: float = None):
    x_ss_stub = md5(payload.encode('utf-8')).hexdigest() if payload else md5("".encode('utf-8')).hexdigest()
    if not unix:
        unix = time.time()
    gorgon_data = Gorgon(params, unix, payload, cookie).get_value()
    return {
        'x-gorgon': gorgon_data['x-gorgon'],
        'x-khronos': gorgon_data['x-khronos'],
        'content-length': str(len(payload)) if payload else "0",
        'x-ss-stub': x_ss_stub.upper(),
        'x-ladon': Ladon.encrypt(int(unix), license_id, aid),
        'x-argus': Argus.get_sign(params, x_ss_stub, int(unix),
            platform=platform,
            aid=aid,
            license_id=license_id,
            sec_device_id=sec_device_id,
            sdk_version=sdk_version_str,
            sdk_version_int=sdk_version
        )
    }

hosts = [
    "api22-normal-c-alisg.tiktokv.com",
    "api19-normal-c-alisg.tiktokv.com",
    "api19-normal-no1a.tiktokv.eu",
    "api19-normal-aion-useast5.us.tiktokv.com",
    "api19-normal-c-useast1a.tiktokv.com",
    "api19-normal-useast4.us.tiktokv.com",
    "api1-normal-useast8.us.tiktokv.com"
]

def get_verify_token(username, password, device_info,):
    device = device_info
    
    
    params1 = {
        "request_tag_from": "h5",
        "fixed_mix_mode": "1",
        "mix_mode": "1",
        "username": SignerPy.xor(username),
        "scene": "1",
        "device_platform": "android",
        "os": "android",
        "ssmix": "a",
        "type": "3736",
        "_rticket": str(round(random.uniform(1.2, 1.6) * 100000000) * -1) + "4632",
        "cdid": device['cdid'],
        "channel": "googleplay",
        "aid": "1233",
        "app_name": "musical_ly",
        "version_code": "370805",
        "version_name": "37.8.5",
        "manifest_version_code": "2023708050",
        "update_version_code": "2023708050",
        "ab_version": "37.8.5",
        "resolution": "1600*900",
        "dpi": "240",
        "device_type": device['device_type'],
        "device_brand": device['device_brand'],
        "language": "en",
        "os_api": "28",
        "os_version": "9",
        "ac": "wifi",
        "is_pad": "0",
        "current_region": "TW",
        "app_type": "normal",
        "sys_region": "US",
        "last_install_time": "1754073240",
        "mcc_mnc": "46692",
        "timezone_name": "Asia/Baghdad",
        "carrier_region_v2": "466",
        "residence": "TW",
        "app_language": "en",
        "carrier_region": "TW",
        "timezone_offset": "10800",
        "host_abi": "arm64-v8a",
        "locale": "en-GB",
        "ac2": "wifi",
        "uoo": "1",
        "op_region": "TW",
        "build_number": "37.8.5",
        "region": "GB",
        "ts": str(round(random.uniform(1.2, 1.6) * 100000000) * -1),
        "iid": device['iid'],
        "device_id": device['device_id'],
        "openudid": device['openudid'],
        "support_webview": "1",
        "okhttp_version": "4.2.210.6-tiktok",
        "use_store_region_cookie": "1",
        "app_version": "37.8.5"
    }

    secret = secrets.token_hex(16)
    cookies1 = {
        "passport_csrf_token": secret,
        "passport_csrf_token_default": secret,
        "install_id": params1["iid"],
    }

    params1_str = urllib.parse.urlencode(params1)
    m1 = SignerPy.sign(params=params1_str, payload="", cookie=cookies1)

    headers1 = {
        'User-Agent': "com.zhiliaoapp.musically/2023708050 (Linux; U; Android 9; en_GB; SM-G998B; Build/SP1A.210812.016;tt-ok/3.12.13.16)",
        'x-ss-stub': m1['x-ss-stub'],
        'x-tt-dm-status': "login=1;ct=1;rt=1",
        'x-ss-req-ticket': m1['x-ss-req-ticket'],
        'x-ladon': m1['x-ladon'],
        'x-khronos': m1['x-khronos'],
        'x-argus': m1['x-argus'],
        'x-gorgon': m1['x-gorgon'],
        'content-type': "application/x-www-form-urlencoded",
        'content-length': "0",
    }

    token = None
    for host in hosts:
        try:
            url1 = f"https://{host}/passport/find_account/tiktok_username/"
            print(f"[*] Getting token from {host}")
            response1 = requests.post(url1, headers=headers1, params=params1, cookies=cookies1, timeout=15,)
            print(f"[*] Find Account Response: {response1.text[:200]}")
            
            data1 = response1.json()
            if data1.get('message') == 'success' and 'data' in data1 and 'token' in data1['data']:
                token = data1['data']['token']
                print(f"[+] Got token: {token}")
                break
        except Exception as e:
            print(f"[-] Failed on {host}: {e}")
            continue
    
    if not token:
        print("[-] Failed to get token!")
        return False, None
    
    current_time = int(time.time())
    
    params2 = {
        'passport-sdk-version': "19",
        'device_platform': "android",
        'os': "android",
        'ssmix': "a",
        '_rticket': str(current_time * 1000 + 354),
        'channel': "googleplay",
        'aid': "1233",
        'app_name': "musical_ly",
        'version_code': "280605",
        'version_name': "28.6.5",
        'manifest_version_code': "2022806050",
        'update_version_code': "2022806050",
        'ab_version': "28.6.5",
        'resolution': "720*1465",
        'dpi': "300",
        'device_type': device['device_type'],
        'device_brand': device['device_brand'],
        'language': "ar",
        'os_api': "33",
        'os_version': "13",
        'ac': "wifi",
        'is_pad': "0",
        'current_region': "SA",
        'app_type': "normal",
        'sys_region': "AE",
        'last_install_time': str(current_time - 10000),
        'timezone_name': "Asia/Riyadh",
        'residence': "SA",
        'app_language': "ar",
        'timezone_offset': "10800",
        'host_abi': "arm64-v8a",
        'locale': "ar",
        'ac2': "wifi5g",
        'uoo': "0",
        'op_region': "SA",
        'build_number': "28.6.5",
        'region': "AE",
        'ts': str(current_time),
        'iid': device['iid'],
        'device_id': device['device_id'],
        'openudid': device['openudid'],
        'support_webview': "1",
        'cronet_version': "d23bd114_2023-01-13",
        'ttnet_version': "4.1.120.12-tiktok",
        'use_store_region_cookie': "1",
        'app_version': "28.6.5"
    }
    
    payload2 = {
        'password': SignerPy.xor(password),
        'account_sdk_source': "app",
        'multi_login': "1",
        'not_login_ticket': token,
        'mix_mode': "1",
    }
    
    params2_str = urllib.parse.urlencode(params2)
    payload2_str = urllib.parse.urlencode(payload2)
    
    secret2 = secrets.token_hex(16)
    cookies2 = {
        "passport_csrf_token": secret2,
        "passport_csrf_token_default": secret2,
        "install_id": params2["iid"],
    }
    
    m2 = sign(
        params=params2_str,
        payload=payload2_str,
        sec_device_id="AadCFwpTyztA5j9L" + "AadCFwpTyztA5j9L",
        cookie=None,
        aid=1233
    )
    
    headers2 = {
        'User-Agent': "com.zhiliaoapp.musically/2022806050 (Linux; U; Android 13; ar; SM-A035F; Build/TP1A.220624.014; Cronet/TTNetVersion:d23bd114 2023-01-13 QuicVersion:5f23035d 2022-11-23)",
        'x-bd-kmsv': "0",
        'x-ss-req-ticket': str(current_time * 1000 + 355),
        'x-tt-passport-csrf-token': secret2,
        'sdk-version': "2",
        'tt-ticket-guard-iteration-version': "0",
        'tt-ticket-guard-version': "3",
        'passport-sdk-settings': "x-tt-token",
        'passport-sdk-sign': "x-tt-token",
        'passport-sdk-version': "19",
        'x-tt-bypass-dp': "1",
        'x-vc-bdturing-sdk-version': "2.3.8.i18n",
        'rpc-persist-pns-region-1': "SA|102358",
        'rpc-persist-pns-region-2': "SA|102358",
        'rpc-persist-pns-region-3': "SA|102358",
        'tt-device-guard-iteration-version': "1",
        'x-tt-request-tag': "n=0;nr=111;bg=0;s=-1;p=0",
        'x-ss-stub': m2['x-ss-stub'],
        'x-tt-trace-id': f"00-{int(current_time * 1000000):x}",
        'x-argus': m2['x-argus'],
        'x-gorgon': m2['x-gorgon'],
        'x-khronos': m2['x-khronos'],
        'x-ladon': m2['x-ladon'],
    }
    
    for host in hosts:
        try:
            url2 = f"https://{host}/passport/account/verify/"
            print(f"[*] Verifying password on {host} with token: {token[:20]}...")
            response2 = requests.post(url2, params=params2, data=payload2, headers=headers2, cookies=cookies2, timeout=15,)
            print(f"[*] Verify Response: {response2.text[:200]}")
            
            resp_data = response2.json()
            if resp_data.get('message') == 'success' and 'data' in resp_data and 'ticket' in resp_data['data']:
                ticket = resp_data['data']['ticket']
                print(f"[+] Password verified! Ticket: {ticket}")
                return True, ticket
        except Exception as e:
            print(f"[-] Verify failed on {host}: {e}")
            continue
    
    return False, None

def get_username_from_session(session_id, device_info):
    cookie = f"sessionid={session_id}"
    
    for host in hosts:
        try:
            params = get_base_params(device_info)
            params['is_oidc_get_token'] = '1'
            params_str = urllib.parse.urlencode(params)

            m = sign(
                params=params_str,
                payload=None,
                sec_device_id=device_info['cdid'] + device_info['openudid'],
                cookie=cookie,
                aid=1233
            )

            current_time = int(time.time())
            headers = {
                'User-Agent': USER_AGENT,
                'Accept': "application/json, text/plain, */*",
                'content-length': "0",
                'tt-ticket-guard-iteration-version': "0",
                'x-ss-req-ticket': str(current_time * 1000 + random.randint(100, 999)),
                'tt-ticket-guard-version': "3",
                'passport-sdk-settings': "x-tt-token",
                'passport-sdk-sign': "x-tt-token",
                'sdk-version': "2",
                'x-tt-dm-status': "login=0;ct=1;rt=6",
                'x-tt-dataflow-id': "671088658",
                'passport-sdk-version': "19",
                'x-vc-bdturing-sdk-version': "2.3.8.i18n",
                'tt-device-guard-iteration-version': "1",
                'content-type': "application/x-www-form-urlencoded",
                'x-ss-stub': m['x-ss-stub'],
                'x-tt-request-tag': "s=-1;p=0;ir-cnt=1;ir-nerr=-356;ir-qerr=85",
                'rpc-persist-pyxis-policy-v-tnc': "1",
                'x-tt-ttnet-origin-host': host,
                'x-ss-dp': "1233",
                'x-argus': m['x-argus'],
                'x-gorgon': m['x-gorgon'],
                'x-khronos': m['x-khronos'],
                'x-ladon': m['x-ladon'],
                'Cookie': cookie
            }

            url = f"https://{host}/passport/account/info/v2/"
            r = requests.get(url, params=params, headers=headers, timeout=15,)
            data = r.json()

            if data.get('message') == 'success':
                info = data.get('data', {})
                username = info.get('username', '')
                if username:
                    return username
            else:
                continue
            
        except Exception as e:
            continue
    
    return None

def make_request(device_info):
    aid = 8311
    app_name = 'tiktok_live_studio'
    user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) TikTokLIVEStudio/1.28.0 Chrome/136.0.7103.59 Electron/36.4.0-alpha.21 TTElectron/36.4.0-alpha.21 Safari/537.36'

    screen_w, screen_h = random_screen()
    locale = random_locale()
    region = random_region()
    tz = random_timezone()
    device_platform = random_from_list(['windows', 'mac', 'linux', 'android', 'ios'])
    device_id = random_digits(20)
    install_id = random_digits(20)
    channel = random_from_list(['studio', 'web', 'mobile', 'desktop', 'live'])
    version_code = random_version()
    browser_name = 'Mozilla'
    browser_platform = random_from_list(['Win32', 'MacIntel', 'Linux x86_64', 'iPhone', 'iPad'])
    browser_version = f"5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{random.randint(100, 140)}.0.{random.randint(1000, 9999)}.{random.randint(10, 99)} Safari/537.36"
    language = locale[:2]
    app_language = language
    webcast_language = language
    webcast_sdk_version = str(random.randint(1000, 2000))
    live_mode = str(random.randint(1, 10))

    params = {
        'aid': aid,
        'app_name': app_name,
        'device_id': device_id,
        'install_id': install_id,
        'channel': channel,
        'version_code': version_code,
        'device_platform': device_platform,
        'timezone_name': tz,
        'screen_width': screen_w,
        'screen_height': screen_h,
        'browser_language': locale,
        'browser_platform': browser_platform,
        'browser_name': browser_name,
        'browser_version': browser_version,
        'language': language,
        'app_language': app_language,
        'webcast_language': webcast_language,
        'priority_region': region,
        'webcast_sdk_version': webcast_sdk_version,
        'live_mode': live_mode,
    }

    data = {
        'channel': random_from_list(['studio', 'web', 'mobile']),
        'app_name': app_name,
        'device_type': random_from_list(['PC', 'Mobile', 'Tablet', 'Console']),
        'os_version': f"{random.randint(10, 15)}.{random.randint(0, 9)}.{random.randint(0, 9999)}",
    }

    headers = {
        'User-Agent': user_agent,
        'Accept': random_from_list(['application/json', 'text/html', '*/*']),
        'Accept-Language': f"{locale},{language};q={random.uniform(0.5, 1):.1f}",
        'Accept-Encoding': random_from_list(['gzip, deflate', 'gzip', 'deflate', 'br']),
        'Cache-Control': random_from_list(['no-cache', 'max-age=0']),
        'Connection': 'keep-alive',
    }

    url = 'https://webcast16-normal-c-alisg.tiktokv.com/passport/oidc/prepare/'
    
    try:
        response_raw = requests.post(url, headers=headers, params=params, data=data, timeout=30, )
        print("[*] Prepare Response:")
        print(response_raw.text)
        print("-" * 50)
        
        response = response_raw.json()
        return response['data']
    except Exception as e:
        print(f"[!] Prepare request failed: {e}")
        return None

def get_tik(host, ses, device_info):
    pr = make_request(device_info)
    if pr is None:
        return None
    
    params = {
        "nonce": pr["nonce"],
        "aid": "8311",
        "state": pr["state"],
        "client_id": "a251b5e0-7489-4622-b4cd-d5a13a4ddc16",
        "redirect_uri": "https://livecenter.tiktok.com/live_studio_auth",
        "account_sdk_source": "pc",
        "app_name": "tiktok_live_studio",
        "device_id": random_digits(19),
        "install_id": random_digits(19),
        "channel": "studio",
        "version_code": "1.33.2",
        "device_platform": "windows",
        "timezone_name": "Asia/Baghdad",
        "screen_width": "1920",
        "screen_height": "1080",
        "browser_language": "en-US",
        "browser_platform": "Win32",
        "browser_name": "Mozilla",
        "browser_version": "5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) TikTokLIVEStudio/1.33.2 Chrome/136.0.7103.59 Electron/36.4.0-alpha.37 TTElectron/36.4.0-alpha.37 Safari/537.36",
        "language": "en",
        "app_language": "en",
        "webcast_language": "en",
        "priority_region": "sa",
        "webcast_sdk_version": "1332",
        "live_mode": "6"
    }
    
    cookies = {
        'sessionid': ses,
    }
    
    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'cache-control': 'max-age=0',
        'content-type': 'application/x-www-form-urlencoded',
        'priority': 'u=0, i',
        'referer': f'https://www.tiktok.com/ucenter_web/onetap_auth?state={pr["state"]}&nonce={pr["nonce"]}&ticket={pr["ticket"]}&client_id=abad793d-e940-42cb-bc89-e6939b1b3b4d&redirect_uri=live-studio-app%3A%2F%2Flogin%2Fcontinue',
        'sec-ch-ua': '"Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36',
    }
    
    data = {
        'passport_csrf_token': '9cf410c7e1601dd3374872d9b7013834',
        'state': pr["state"],
        'nonce': pr["nonce"],
        'redirect_uri': 'live-studio-app://login/continue',
        'client_id': 'abad793d-e940-42cb-bc89-e6939b1b3b4d',
        'aid': '1459',
    }
    
    url = "https://www.tiktok.com/passport/web/oidc/auth/"
    response = requests.post(url, params=params, headers=headers, cookies=cookies, data=data, allow_redirects=False, )
    
    print("[*] Auth Response Status:", response.status_code)
    print("[*] Auth Response Headers:", dict(response.headers))
    print("-" * 50)
    
    if response.status_code in [301, 302, 303, 307, 308]:
        location = response.headers.get('Location', '')
        print(f"[*] Redirect Location: {location[:200]}...")
        
        if 'id_token=' in location:
            parsed = urllib.parse.urlparse(location)
            params_qs = urllib.parse.parse_qs(parsed.query)
            id_token = params_qs.get('id_token', [None])[0]
            
            if id_token:
                print(f"[+] Extracted id_token from redirect: {id_token[:50]}...")
                return {
                    'id_token': id_token,
                    'ticket': pr["ticket"],
                    'state': pr["state"],
                }
            else:
                print("[-] No id_token found in Location header")
                return None
        else:
            print("[-] No id_token in redirect URL")
            return None
    
    try:
        response_json = response.json()
        if 'data' in response_json and 'id_token' in response_json['data']:
            id_token = response_json['data']['id_token']
            print(f"[+] Extracted id_token from JSON: {id_token[:50]}...")
            return {
                'id_token': id_token,
                'ticket': pr["ticket"],
                'state': pr["state"],
            }
    except:
        pass
    
    if 'Set-Cookie' in response.headers:
        set_cookie = response.headers['Set-Cookie']
        if '__Host-passport-oidc-id-token' in set_cookie:
            match = re.search(r'__Host-passport-oidc-id-token=([^;]+)', set_cookie)
            if match:
                id_token = urllib.parse.unquote(match.group(1))
                print(f"[+] Extracted id_token from cookie: {id_token[:50]}...")
                return {
                    'id_token': id_token,
                    'ticket': pr["ticket"],
                    'state': pr["state"],
                }
    
    print("[-] Failed to extract id_token")
    return None

def studo(host, payload, req, device_array):
    params = {
        "request_tag_from": "h5",
        "device_platform": "android",
        "os": "android",
        "ssmix": "a",
        "channel": "googleplay",
        "aid": "567753",
        "app_name": "musical_ly",
        "version_code": "370805",
        "version_name": "25.9.4",
        "manifest_version_code": "6041890",
        "update_version_code": "6041890",
        "ab_version": "25.9.4",
        "app_version": "25.9.4",
        "resolution": "1080*2289",
        "dpi": "480",
        "device_type": device_array['device_type'],
        "device_brand": device_array['device_brand'],
        "language": "en",
        "os_api": "29",
        "os_version": "10",
        "ac": "wifi",
        "is_pad": "0",
        "current_region": "IQ",
        "app_type": "normal",
        "sys_region": "IQ",
        "last_install_time": "1771714384",
        "timezone_name": "Asia/Baghdad",
        "residence": "IQ",
        "app_language": "en",
        "timezone_offset": "10800",
        "host_abi": "arm64-v8a",
        "locale": "ar",
        "ac2": "wifi",
        "uoo": "1",
        "op_region": "IQ",
        "build_number": "25.9.4",
        "region": "IQ",
        "support_webview": "1",
        "cronet_version": "75b93580_2024-11-28",
        "ttnet_version": "4.1.103.103-ul",
        "use_store_region_cookie": "1",
        **device_array
    }
    url = f"https://{host}/passport/oidc/login/"
    mo = params["version_code"]
    mod = params["device_type"]
    oss = params["os_version"]
    headers = {
        'User-Agent': f"com.ss.android.tt.creator/{mo} (Linux; U; Android {oss}; en_US; {mod}; Build/NRD90M.G955NKSU1AQDC;tt-ok/3.12.13.21)",
    }
    try:
        headers.update(SignerPy.sign(params=params, payload=payload, version=8404, aid=567753))
        response = req.post(url, params=params, data=payload, headers=headers, )
        print("[*] OIDC Login Response:")
        print(response.text)
        print(response.headers)
        print("-" * 50)
        if 'session_key' in (response.text):
            return True, response.json()["data"]["session_key"], None, None, None
        elif 'X-Tt-Verify-Idv-Decision-Conf' in response.headers:
            decision_conf = json.loads(response.headers['X-Tt-Verify-Idv-Decision-Conf'])
            passport_ticket = decision_conf['passport_ticket']
            pseudo_id_type_3 = None
            for extra in decision_conf['extra']:
                if extra['type'] == 3:
                    pseudo_id_type_3 = extra['pseudo_id']
                    break
            return pseudo_id_type_3, passport_ticket, response.json().get('data').get('verify_ticket'), device_array, headers
        else:
            return False, None, None, None, None
    except Exception as e:
        print(f"[!] Error in studo: {e}")
        return False, None, None, None, None

def convert(sess, passs):
    device_info = get_device_from_file()
    device_info['session_id'] = sess
    print(f"[*] Using device: {device_info['device_type']} - {device_info['device_brand']}")
    print(f"[*] Device ID: {device_info['device_id']}")
    print(f"[*] IID: {device_info['iid']}")
    print(f"[*] CDID: {device_info['cdid']}")
    
    print("[*] Getting username from session...")
    username = get_username_from_session(sess, device_info)
    if not username:
        print("[-] Failed to get username from session!")
        return "Dead"
    
    print(f"[+] Username found: {username}")
    
    print("[*] Verifying password...")
    verified, ticket = get_verify_token(username, passs, device_info)
    if not verified:
        print("[-] Password verification failed!")
        return "Dead"
    
    print("[+] Password verified successfully!")
    
    for host in hosts:
        print(f"[*] Trying host: {host}")
        
        data = get_tik(host, sess, device_info)
        if not data:
            print(f"[-] Failed to get ticket data from {host}")
            continue
        
        print("[*] Got ticket data, proceeding to OIDC login...")
        device_array = get_dev(device_info)
        
        try:
            pse, session_key, veri, params, headers = studo(host, data, requests.Session(), device_array)
            
            if pse == True and session_key:
                with open('result.txt', 'a') as f:
                    f.write(session_key + "\n")
                print(f"[+] Success! Session key: {session_key[:20]}...")
                return session_key
            
            elif pse:
                try:
                    params_log = {
                        '': "",
                        'request_tag_from': "h5",
                        'password': SignerPy.xor(passs),
                        'challenge_type': "3",
                        'fixed_mix_mode': "1",
                        'skip_handler': "error_handler",
                        'pseudo_id': pse,
                        'mix_mode': "1",
                        'passport_ticket': session_key,
                        'action': "5",
                        'device_platform': "android",
                        'os': "android",
                        'ssmix': "a",
                        'channel': "googleplay",
                        'aid': "567753",
                        'app_name': "musical_ly",
                        'version_code': "370805",
                        'version_name': "37.8.5",
                        'manifest_version_code': "2023708050",
                        'update_version_code': "2023708050",
                        'ab_version': "37.8.5",
                        'resolution': "1080*2289",
                        'dpi': "480",
                        'language': "en",
                        'os_api': "29",
                        'os_version': "10",
                        'ac': "wifi",
                        'is_pad': "0",
                        'current_region': "IQ",
                        'app_type': "normal",
                        'sys_region': "IQ",
                        'last_install_time': "1779897009",
                        'timezone_name': "Asia/Baghdad",
                        'residence': "IQ",
                        'app_language': "en",
                        'timezone_offset': "10800",
                        'host_abi': "arm64-v8a",
                        'locale': "en-GB",
                        'ac2': "wifi",
                        'uoo': "1",
                        'op_region': "IQ",
                        'build_number': "37.8.5",
                        'region': "IQ",
                        'support_webview': "1",
                        'cronet_version': "75b93580_2024-11-28",
                        'ttnet_version': "4.2.210.6-tiktok",
                        'use_store_region_cookie': "1",
                        **params
                    }
                    url_log = f"https://{host}/passport/aaas/authenticate/"
                    payload3 = {
                        'mix_mode': "1",
                        'password': SignerPy.xor(passs),
                        'pseudo_id': pse,
                        'challenge_type': "3",
                        'action': "5",
                        'passport_ticket': session_key,
                        'skip_handler': "error_handler",
                        'fixed_mix_mode': "1"
                    }
                    params_log.update(payload3)
                    headers.update(SignerPy.sign(params=params_log, payload=payload3, version=8404, aid=567753))
                    response3 = requests.post(url_log, params=params_log, data=payload3, headers=headers,)
                    print("[*] Authenticate Response:")
                    print(response3.text)
                    print("-" * 50)
                    
                    if 'success' in (response3.text):
                        pse2, session_key2, veri2, params2, headers2 = studo(host, data, requests.Session(), device_array)
                        if pse2 == True and session_key2:
                            with open('result.txt', 'a') as f:
                                f.write(session_key2 + "\n")
                            print(f"[+] Success! Session key: {session_key2[:20]}...")
                            return session_key2
                except Exception as e:
                    print(f"[!] Error in log: {e}")
                    continue
            else:
                print(f"[-] OIDC login failed on {host}")
                continue
                
        except Exception as e:
            print(f"[!] Error on {host}: {e}")
            continue
    
    return "Dead"

if __name__ == "__main__":
    
    session = input("[?] Enter session ID : ").strip()
    password = input("[?] Enter password : ").strip()
    
    if not session or not password:
        exit("[-] Session ID and Password are required!")
    
    print(f"\n[*] Processing session: {session[:20]}...")
    print("[*] Please wait...\n")
    
    result = convert(session, password)
    
    print("\n" + "-" * 50)
    if result == "Dead":
        print("[-] Conversion failed! (Dead)")
    elif result:
        print(f"[+] Success! Session key saved to result.txt")
        print(f"[+] Session key: {result}")
    else:
        print("[-] Conversion failed!")
