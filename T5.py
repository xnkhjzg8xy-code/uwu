import requests
import re
import time
import uuid
import binascii
import os
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor as ThreadPoolX
import random
import threading

try:
    from TikSign import Newparams, UserAgentTik, sign, xor, Argus
except:
    os.system("pip install TikSign==0.2.9999999")
    from TikSign import Newparams, UserAgentTik, sign, xor, Argus
import webbrowser
webbrowser.open('https://t.me/ali313eme')
# تعريف الألوان
R = "\x1b[38;5;75m"
W = "\x1b[38;5;15m"
BOLD = "\033[1m"
RESET = "\033[0m"
BLUE_BRIGHT = "\033[1;94m"
CYAN = "\033[1;36m"

# اللوجو
LOGO = f"""{R}⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠋⠁⠀⠀⠈⠉⠙⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
{R}⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿
{R}⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢻⣿⣿⣿⣿⣿⣿⣿
{R}⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⢀⣠⣤⣤⣤⣤⣄⠀⠀⠀⠹⣿⣿⣿⣿⣿⣿
{R}⣿⣿⣿⣿⣿⣿⣿⠁⠀⠀⠀⠀⠾⣿⣿⣿⣿⠿⠛⠉⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿
{R}⣿⣿⣿⣿⣿⣿⡏⠀⠀⠀⣤⣶⣤⣉⣿⣿⡯⣀⣴⣿⡗⠀⠀⠀⠀⣿⣿⣿⣿⣿
{R}⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⡈⠀⠀⠉⣿⣿⣶⡉⠀⠀⣀⡀⠀⠀⠀⢻⣿⣿⣿⣿
{R}⣿⣿⣿⣿⣿⣿⡇⠀⠀⠸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠇⠀⠀⠀⢸⣿⣿⣿⣿
{R}⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠉⢉⣽⣿⠿⣿⡿⢻⣯⡍⢁⠄⠀⠀⠀⣸⣿⣿⣿⣿
{R}⣿⣿⣿⣿⣿⣿⣿⡄⠀⠀⠐⡀⢉⠉⠀⠠⠀⢉⣉⠀⡜⠀⠀⠀⠀⣿⣿⣿⣿⣿
{R}⣿⣿⣿⣿⣿⣿⠿⠁⠀⠀⠀⠘⣤⣭⣟⠛⠛⣉⣁⡜⠀⠀⠀⠀⠀⠛⠿⣿⣿⣿
{R}⡿⠟⠛⠉⠉⠀⠀⠀⠀⠀⠀⠀⠈⢻⣿⡀⠀⣿⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉
{R}╭━━━┳━━━╮
{R}┃╭━╮┃╭━╮┃
{R}┃╰━╯┃╰━━╮
{R}┃╭━━┻━━╮┃
{R}┃┃╱╱┃╰━╯┃
{R}╰╯╱╱╰━━━╯{RESET}"""

class TikTokLiveBot:
    def __init__(self, username, sessions_file, comments_file, proxy=None):
        self.username = username.lstrip('@')
        self.sessions = self.load_sessions(sessions_file)
        self.comments = self.load_comments(comments_file)
        self.proxy = proxy
        self.user_id = None
        self.room_id = None
        self.lock = threading.Lock()
        self.comment_index = 0
        self.success_count = 0
        self.fail_count = 0
        self.params_template = self.get_params_template()
        
    def get_params_template(self):
        return {
            "_rticket": "@p7s7s",
            "manifest_version_code": "410803",
            "app_language": "ar",
            "app_type": "normal",
            "iid": "Ahmed",
            "app_package": "com.zhiliaoapp.musically.go",
            "channel": "googleplay",
            "device_type": "Redmi Note 8 Pro",
            "language": "ar",
            "host_abi": "arm64-v8a",
            "locale": "ar",
            "resolution": "1080*2220",
            "openudid": "Ahmed",
            "update_version_code": "410803",
            "ac2": "0",
            "cdid": "mahos",
            "sys_region": "EG",
            "os_api": "30",
            "timezone_name": "Asia/Aden",
            "dpi": "440",
            "carrier_region": "YE",
            "ac": "mobile",
            "os": "android",
            "device_id": "Hrani",
            "os_version": "11",
            "timezone_offset": "10800",
            "app_name": "musically_go",
            "ab_version": "41.8.3",
            "version_name": "41.8.3",
            "device_brand": "Redmi",
            "op_region": "YE",
            "ssmix": "a",
            "device_platform": "android",
            "build_number": "41.8.3",
            "region": "EG",
            "aid": "1340",
            "ts": "Ahmed",
            "webcast_sdk_version": "2640",
            "webcast_language": "ar",
            "webcast_locale": "ar_EG",
            "version_code": "270300"
        }
    
    def load_sessions(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            sessions = [line.strip() for line in f if line.strip()]
        if not sessions:
            raise Exception(f"{BOLD}{BLUE_BRIGHT}No sessions found in file{RESET}")
        return sessions
    
    def load_comments(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            comments = [line.strip() for line in f if line.strip()]
        if not comments:
            raise Exception(f"{BOLD}{BLUE_BRIGHT}No comments found in file{RESET}")
        return comments
    
    def get_proxy_dict(self):
        if not self.proxy:
            return None
        return {
            "http": self.proxy,
            "https": self.proxy
        }
    
    def get_user_info(self):
        proxies = self.get_proxy_dict()
        
        for session in self.sessions[:5]:
            try:
                response = requests.get(f"https://www.tiktok.com/@{self.username}", headers={
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                    "Accept-Language": "en-US,en;q=0.9",
                    "Connection": "keep-alive",
                    "Upgrade-Insecure-Requests": "1",
                    "Cookie": f"sessionid={session}"
                }, timeout=10, proxies=proxies)
                
                try:
                    getting = response.text.split('webapp.user-detail"')[1].split('"RecommendUserList"')[0]
                    user_id = getting.split('id":"')[1].split('",')[0]
                except:
                    user_id = ""
                
                ss = re.search(r'"roomId"\s*:\s*"(\d+)"', response.text)
                if ss:
                    self.user_id = user_id
                    self.room_id = ss.group(1)
                    return True
            except:
                continue
        return False
    
    def enter_room(self, session):
        proxies = self.get_proxy_dict()
        params = self.params_template.copy()
        params.update(Newparams())
        
        payload = {
            'room_id': self.room_id,
            'hold_living_room': "1",
            'is_login': "1",
            'anchor_id': self.user_id,
            'enter_method': "live_cover",
            'enter_source': "live_merge-live_cover",
        }
        
        ua = UserAgentTik(params)
        params["device_type"] = ua["type"]
        params["device_brand"] = ua["brand"]
        
        signs = sign(params=urlencode(params), payload=urlencode(payload))
        
        headers = {
            "User-Agent": ua["User-Agent"],
            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
            'Accept-Encoding': "gzip",
            'rpc-persist-pyxis-policy-v-tnc': "1",
            'x-ss-dp': "1340",
            'response-format': "json",
            'x-vc-bdturing-sdk-version': "2.3.15.i18n",
            'x-tt-store-region': "ye",
            'x-tt-store-region-src': "uid",
            'Cookie': f"sessionid={session}"
        }
        headers.update(signs)
        
        try:
            response = requests.post(
                "https://webcast16-normal-c-alisg.tiktokv.com/webcast/room/enter/",
                data=payload, headers=headers, params=params, proxies=proxies, timeout=10
            )
            return "nickname" in response.text or "bio_description" in response.text or "data" in response.text
        except Exception as e:
            return False
    
    def send_comment(self, session, comment):
        proxies = self.get_proxy_dict()
        params = self.params_template.copy()
        params.update(Newparams())
        
        timestamp_ms = int(round(time.time() * 1000))
        timestamp = int(time.time())
        
        payload = {
            'room_id': self.room_id,
            'emotes_with_index': "",
            'anchor_id': self.user_id,
            'is_ad': "0",
            'input_type': "0",
            'enter_source': "",
            'post_anyway': "0",
            'client_start_timestamp_millisecond': str(timestamp_ms),
            'content': comment,
            'enter_method': "live_cell",
            'enter_from_merge': "homepage_follow",
            'tag': "live_ad",
            'request_id': f"{timestamp}{random.randint(1000,9999)}"
        }
        
        ua = UserAgentTik(params)
        params["device_type"] = ua["type"]
        params["device_brand"] = ua["brand"]
        params["_rticket"] = timestamp_ms
        params["ts"] = timestamp
        params["cdid"] = str(uuid.uuid4())
        params["openudid"] = binascii.hexlify(os.urandom(8)).decode()
        
        signs = sign(params=urlencode(params), payload=urlencode(payload))
        
        headers = {
            "User-Agent": ua["User-Agent"],
            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
            'Accept-Encoding': "gzip",
            'rpc-persist-pyxis-policy-v-tnc': "1",
            'x-ss-dp': "1340",
            'response-format': "json",
            'x-vc-bdturing-sdk-version': "2.3.15.i18n",
            'x-tt-store-region': "ye",
            'x-tt-store-region-src': "uid",
            'Cookie': f"sessionid={session}"
        }
        headers.update(signs)
        
        try:
            response = requests.post(
                "https://webcast22-normal-c-alisg.tiktokv.com/webcast/room/chat/",
                data=payload, headers=headers, params=params, proxies=proxies, timeout=5
            )
            
            with self.lock:
                if "nickname" in response.text or "data" in response.text or "status_code" in response.text:
                    self.success_count += 1
                    return True
                else:
                    self.fail_count += 1
                    return False
        except:
            with self.lock:
                self.fail_count += 1
            return False
    
    def comment_worker(self, session):
        while True:
            try:
                with self.lock:
                    comment = self.comments[self.comment_index % len(self.comments)]
                    self.comment_index += 1
                
                success = self.send_comment(session, comment)
                
                if success:
                    print(f"{BOLD}{CYAN}[+] {W}Comment sent: {comment[:40]} {CYAN}(Session: {session[:8]}...){RESET}")
                else:
                    print(f"{BOLD}{R}[-] {W}Failed: {comment[:40]} {R}(Session: {session[:8]}...){RESET}")
                
            except Exception as e:
                print(f"{BOLD}{R}[!] Error: {str(e)[:50]}{RESET}")
    
    def run(self):
        print(f"{BOLD}{CYAN}Fetching live room information...{RESET}")
        
        if not self.get_user_info():
            print(f"{BOLD}{R}User is not live or username is incorrect{RESET}")
            return
        
        print(f"{BOLD}{CYAN}- Found live room : {W}{self.room_id}{RESET}")
        print(f"{BOLD}{CYAN}- Anchor ID : {W}{self.user_id}{RESET}")
        print(f"{BOLD}{CYAN}- Entering rooms with all sessions...{RESET}")
        
        valid_sessions = []
        
        with ThreadPoolX(max_workers=50) as executor:
            futures = {executor.submit(self.enter_room, session): session for session in self.sessions}
            for future in futures:
                session = futures[future]
                try:
                    if future.result(timeout=10):
                        valid_sessions.append(session)
                        print(f"{BOLD}{CYAN}[+] Session {W}{session[:10]}... {CYAN}entered successfully{RESET}")
                    else:
                        print(f"{BOLD}{R}[-] Session {W}{session[:10]}... {R}failed to enter{RESET}")
                except:
                    print(f"{BOLD}{R}[-] Session {W}{session[:10]}... {R}timeout{RESET}")
        
        if not valid_sessions:
            print(f"{BOLD}{R}No valid sessions found{RESET}")
            return
        
        print(f"\n{BOLD}{CYAN}- Starting comment bot with {W}{len(valid_sessions)}{CYAN} sessions{RESET}")
        print(f"{BOLD}{CYAN}- Total comments loaded : {W}{len(self.comments)}{RESET}")
        
        threads = min(len(valid_sessions) * 3, 100)
        with ThreadPoolX(max_workers=threads) as executor:
            futures = []
            for session in valid_sessions:
                for _ in range(3):
                    futures.append(executor.submit(self.comment_worker, session))
            
            try:
                while True:
                    time.sleep(5)
                    with self.lock:
                        total = self.success_count + self.fail_count
                        speed = total / 5
                        print(f"{BOLD}{BLUE_BRIGHT}[STATS] {W}Success: {CYAN}{self.success_count} {W}| Failed: {R}{self.fail_count} {W}| Speed: {CYAN}{speed:.1f} {W}comments/sec{RESET}")
                    self.success_count = 0
                    self.fail_count = 0
            except KeyboardInterrupt:
                print(f"\n{BOLD}{R}Stopping bot...{RESET}")


if __name__ == "__main__":
    print(LOGO)
    print(f"""{BOLD}{CYAN}
==========================================
        TikTok Live Comment PS
          Version 1.0 😈
==========================================
{RESET}""")
    print()
    username = input(f"{BOLD}{CYAN}- {W}Enter your username {CYAN}: {RESET}")
    sessions_file = input(f"{BOLD}{CYAN}- {W}Enter your file sessions {CYAN}: {RESET}")
    comments_file = input(f"{BOLD}{CYAN}- {W}Enter your file comments {CYAN}: {RESET}")
    proxy = input(f"{BOLD}{CYAN}- {W}Enter your Proxy (press Enter to skip) {CYAN}: {RESET}")
    
    if not proxy.strip():
        proxy = None
    
    print()
    bot = TikTokLiveBot(username, sessions_file, comments_file, proxy)
    bot.run()
