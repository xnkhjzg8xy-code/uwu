import requests
from user_agent import generate_user_agent

DEV_NAME = "By 2019"
# رابط مؤقت لحين تجهيز رابط ثابت
GIF_URL = (
    "https://cdn.discordapp.com/attachments/1580512610585944104/"
    "1582384086385950791/BF9763C4-2A73-4A32-A0D5-08D7C4913086.gif"
    "?ex=6b228d85&is=6b213c05&hm=971f3ad7a57179047eec2f2c69a2459ff58295882a23413491fbb84034be4568&"
)


def post_webhook(webhook_url, content, gif_url=None):
    payload = {"content": content}
    if gif_url:
        payload["embeds"] = [{"image": {"url": gif_url}}]
    try:
        requests.post(webhook_url, json=payload, timeout=10)
    except Exception:
        pass


webhook_url = input('WEBHOOK :- ').strip().strip('"').strip("'")

test_msg = (
    "**اشتغلت الاداه**\n"
    "**اي صيد ينصاد ينرسلك علطول على الويب هوك**\n\n"
    f"{DEV_NAME}"
)
post_webhook(webhook_url, test_msg, GIF_URL)

link =input('رابط الفيديو:- ')
rk = requests.get('https://leofame.com/ar/free-tiktok-views').cookies.get_dict()

token = rk['token']
ci_session = rk['ci_session']

cookies = {
    'token': token,
    'ci_session': ci_session,
    'cfz_google-analytics_v4': '%7B%22mHFS_engagementDuration%22%3A%7B%22v%22%3A%220%22%2C%22e%22%3A1802429162397%7D%2C%22mHFS_engagementStart%22%3A%7B%22v%22%3A%221770893162397%22%2C%22e%22%3A1802429162397%7D%2C%22mHFS_counter%22%3A%7B%22v%22%3A%2230%22%2C%22e%22%3A1802429162397%7D%2C%22mHFS_ga4sid%22%3A%7B%22v%22%3A%221890068691%22%2C%22e%22%3A1770894962397%7D%22mHFS_session_counter%22%3A%7B%22v%22%3A%221%22%2C%22e%22%3A1802429162397%7D%2C%22mHFS_ga4%22%3A%7B%22v%22%3A%223736dbf0-ab40-41b6-ba4c-0f39f3dcb3ac%22%2C%22e%22%3A1802429162397%7D%2C%22mHFS_let%22%3A%7B%22v%22%3A%221770893162397%22%2C%22e%22%3A1802429162397%7D%7D',
}

headers = {
    'authority': 'leofame.com',
    'accept': '*/*',
    'accept-language': 'ar-EG,ar;q=0.9,en-US;q=0.8,en;q=0.7',
    'content-type': 'application/x-www-form-urlencoded',
    'origin': 'https://leofame.com',
    'referer': 'https://leofame.com/ar/free-tiktok-views',
    'sec-ch-ua': '"Chromium";v="137", "Not/A)Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Linux"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'User-Agent': str(generate_user_agent()),
}

params = {
    'api': '1',}

data = {
    'token': token,
    'timezone_offset': 'Asia/Baghdad',
    'free_link': link,
}

response = requests.post(
    'https://leofame.com/ar/free-tiktok-views',
    params=params,
    cookies=cookies,
    headers=headers,
    data=data
)

if "success" in response.text:
    print('تم الرشق انتظر قليلا------')
    hit_msg = (
        "**TikTok**\n\n"
        f"**تم الرسًق  ( {link} )**\n\n"
        f"**{DEV_NAME}**"
    )
    post_webhook(webhook_url, hit_msg, GIF_URL)
else:
    print('غير الرابط او انتظر 24 ساعة-----')
