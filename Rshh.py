import requests
from user_agent import generate_user_agent as ua
import webbrowser
#— — — — — — — — — — — — —
Z = '\033[1;31m' #احمر
X = '\033[1;33m' #اصفر
Z1 = '\033[2;31m' #احمر ثاني
F = '\033[2;32m' #اخضر
A = '\033[2;34m'#اورق
C = '\033[2;35m' #وردي
S = '\033[2;36m'#سمائي
G = '\033[1;34m' #ازرق فاتح
HH='\033[1;34m' #ازرق فاتح
M = '\x1b[1;37m'#ابیض
W1 = '\x1b[1;97m'
#— — — — — — — — — — — — —
GE,BE,GI,BI=0,0,0,0
#— — — — — — — — — — — — —
webbrowser.open('https://t.me/R_ZJZ')
import os
try:
 from cfonts import render, say
except:
 os.system('pip install python-cfonts')
output = render(' Tiks', colors=['yellow', 'blue'], align='center')
print(output)
print(f'{X}—'*55)
print(f'''{X} •.,¸¸,.•´¯{Z} رشق تيك توك مدفوع {X}¯•.,¸¸,.•´
 ''')
print(f'{X}—'*55)
re_like = requests.get('https://leofame.com/ar/free-tiktok-likes').cookies.get_dict()
re_viewe = requests.get('https://leofame.com/ar/free-tiktok-views').cookies.get_dict()
re_folo = requests.get('https://leofame.com/ar/free-tiktok-followers').cookies.get_dict()
ci_like=re_like['ci_session']
token_like=re_like['token']
ci_viewe=re_viewe['ci_session']
token_viewe=re_viewe['token']
ci_folo=re_folo['ci_session']
token_folo=re_folo['token']
print(f'{X}-'*50)
print(f'{F}[1] - {Z}Showering likes 40 Like')
print(f'{F}[2] - {Z}Showering Viewe 300 viewe')
print(f'{F}[3] - {Z}Showering followers 10 Followers')
print(f'{X}-'*50)
chooes=int(input(f' CHOOSE : '))
os.system('clear')
webbrowser.open('https://t.me/+-RI8FhLv6s82ZGY8')
if chooes == 1:
	print(output)
	print(f'{X}-'*50)
	url_like=input(f'  رابط الفيديو : ')
	cookies = {
	    'ci_session':ci_like,
	    'token':token_like,
	    'cfzs_google-analytics_v4': '%7B%22mHFS_pageviewCounter%22%3A%7B%22v%22%3A%222%22%7D%7D',
	    'cf_clearance': 'g3i9HeEF..7aB7MJ4onniibYj9UHpqLuAihLezJgKUg-1786843713-1.2.1.1-kiIPo5ZmnGgquZswnVVmVPHqt8c3U1qd2ck8PIH3JwCgezGF2BAZah3AhqYfD899hgQBLg6OXTfzvnDOgNkvFiiEOWU7GhmdjQ71zLoIQTLY1Nl5i2InqoBCnwJYustjGuRo4mnAHEtld2BFt4kc1p__Elb.zAEaqXi7JoXz73TMdOAN5h_k1rzX5_nlPrdDvK3laHetXUsk.Db0cnNB6uR8NMe8ZyWPXXq5HN.yWUu2_EwtLkwzhUYeZzEzqTyP914Q_Rb3Qja4TIKv1zUfbkQE1K6gO5rfYuDrFiFv8QEnPWdD95rF2.EkrSbV.2XakgTHUXIF6mnf90c81706RThdJAK51QxmHMs_4H80LZo',
	    'cfz_google-analytics_v4': '%7B%22mHFS_engagementDuration%22%3A%7B%22v%22%3A%220%22%2C%22e%22%3A1818379730448%7D%2C%22mHFS_engagementStart%22%3A%7B%22v%22%3A1786843729483%2C%22e%22%3A1818379731699%7D%2C%22mHFS_counter%22%3A%7B%22v%22%3A%2258%22%2C%22e%22%3A1818379730448%7D%2C%22mHFS_session_counter%22%3A%7B%22v%22%3A%2210%22%2C%22e%22%3A1818379730448%7D%2C%22mHFS_ga4%22%3A%7B%22v%22%3A%223e9ee76f-b930-4824-ba0a-119abe9df101%22%2C%22e%22%3A1818379730448%7D%2C%22mHFS_let%22%3A%7B%22v%22%3A%221786843730448%22%2C%22e%22%3A1818379730448%7D%2C%22mHFS_ga4sid%22%3A%7B%22v%22%3A%22611987749%22%2C%22e%22%3A1786845530448%7D%7D',
	}
	
	headers = {
	    'authority': 'leofame.com',
	    'accept': '*/*',
	    'accept-language': 'ar-EG,ar;q=0.9,en-US;q=0.8,en;q=0.7',
	    'content-type': 'application/x-www-form-urlencoded',
	    'origin': 'https://leofame.com',
	    'referer': 'https://leofame.com/ar/free-tiktok-likes',
	    'user-agent':str(ua()),
	}
	
	params = {
	    'api': '1',
	}
	
	data = {
	    'token':token_like,
	    'timezone_offset': 'Asia/Riyadh',
	    'timezone_offset_2': 'abcd',
	    'free_link': url_like,
	    'quantity': '40',
	}
	
	response = requests.post('https://leofame.com/ar/free-tiktok-likes', params=params, cookies=cookies, headers=headers, data=data).text
	if "success" in response:
		print('{F} تم رشق 🟢 ')
	else:
		print(f' {Z} فشل بالرشق 🔴')
		
if chooes == 2:
	print(output)
	print(f'{X}-'*50)
	url_viewe=input(f'  رابط الفيديو : ')
	cookies = {
	    'ci_session':ci_viewe,
	    'token':token_viewe,
	    'cf_clearance': 'fU.v7_HSjPlBHHuz2F2UkPqbnw7AfyujBvP5Iz5cIAY-1786844291-1.2.1.1-ZhZDkKSJ7AN.k8qNlTwnQbOC6llxM_QVpGv.YBuyyKztWQbmPgn1baHd.Tvzqy4US1shmW1RCZ._O1WLm1aypxZrZ2Rm0RWwVmQo8F5qWY_HMo3gcIMM9rETMOGyoS7YBf3b1KXtYr.QBcEHUiOmT6Cg2EX7nwD6QctVRUoY946Of30PZ4ysPX5ka8TO.Ota7_W2K0R2bk44WR1kHtMY9oIO_Ggrqze0e8eNmqyrJW7SyoownZYNemrHhqmccqcH7M8yIjZppBCanG2RR2CkMkNbG.TMO3lX3_u2X3qKoUasJUYR0tcmRiPNuAGJPBJLT_76oPwVfaivMd0sVEKIT0giaziUXsSEjwhhlvuL3_Y',
	    'cfzs_google-analytics_v4': '%7B%22mHFS_pageviewCounter%22%3A%7B%22v%22%3A%222%22%7D%7D',
	    'cfz_google-analytics_v4': '%7B%22mHFS_engagementDuration%22%3A%7B%22v%22%3A%227141%22%2C%22e%22%3A1818380301291%7D%2C%22mHFS_engagementStart%22%3A%7B%22v%22%3A1786844303621%2C%22e%22%3A1818380305952%7D%2C%22mHFS_counter%22%3A%7B%22v%22%3A%2261%22%2C%22e%22%3A1818380294150%7D%2C%22mHFS_session_counter%22%3A%7B%22v%22%3A%2210%22%2C%22e%22%3A1818380294150%7D%2C%22mHFS_ga4%22%3A%7B%22v%22%3A%223e9ee76f-b930-4824-ba0a-119abe9df101%22%2C%22e%22%3A1818380294150%7D%2C%22mHFS_let%22%3A%7B%22v%22%3A%221786844294150%22%2C%22e%22%3A1818380294150%7D%2C%22mHFS_ga4sid%22%3A%7B%22v%22%3A%22611987749%22%2C%22e%22%3A1786846094150%7D%7D',
	}
	
	headers = {
	    'authority': 'leofame.com',
	    'accept': '*/*',
	    'accept-language': 'ar-EG,ar;q=0.9,en-US;q=0.8,en;q=0.7',
	    'content-type': 'application/x-www-form-urlencoded',
	    'origin': 'https://leofame.com',
	    'referer': 'https://leofame.com/ar/free-tiktok-views',
	    'user-agent':str(ua()),
	}
	
	params = {
	    'api': '1',
	}
	
	data = {
	    'token':token_viewe,
	    'timezone_offset': 'Asia/Riyadh',
	    'timezone_offset_2': 'abcd',
	    'free_link':url_viewe,
	    'quantity': '300',
	}
	
	response = requests.post('https://leofame.com/ar/free-tiktok-views', params=params, cookies=cookies, headers=headers, data=data).text
	if "success" in response:
		print('{F} تم رشق 🟢 ')
	else:
		print(f' {Z} فشل بالرشق 🔴')
		
if chooes == 3:
	print(output)
	print(f'{X}-'*50)
	url_users=input(f' يوزر الحساب : ')
	cookies = {
	    'ci_session':ci_folo,
	    'token':token_folo,
	    'cf_clearance': 'fU.v7_HSjPlBHHuz2F2UkPqbnw7AfyujBvP5Iz5cIAY-1786844291-1.2.1.1-ZhZDkKSJ7AN.k8qNlTwnQbOC6llxM_QVpGv.YBuyyKztWQbmPgn1baHd.Tvzqy4US1shmW1RCZ._O1WLm1aypxZrZ2Rm0RWwVmQo8F5qWY_HMo3gcIMM9rETMOGyoS7YBf3b1KXtYr.QBcEHUiOmT6Cg2EX7nwD6QctVRUoY946Of30PZ4ysPX5ka8TO.Ota7_W2K0R2bk44WR1kHtMY9oIO_Ggrqze0e8eNmqyrJW7SyoownZYNemrHhqmccqcH7M8yIjZppBCanG2RR2CkMkNbG.TMO3lX3_u2X3qKoUasJUYR0tcmRiPNuAGJPBJLT_76oPwVfaivMd0sVEKIT0giaziUXsSEjwhhlvuL3_Y',
	    'cfzs_google-analytics_v4': '%7B%22mHFS_pageviewCounter%22%3A%7B%22v%22%3A%221%22%7D%7D',
	    'cfz_google-analytics_v4': '%7B%22mHFS_engagementDuration%22%3A%7B%22v%22%3A%224902%22%2C%22e%22%3A1818380607389%7D%2C%22mHFS_engagementStart%22%3A%7B%22v%22%3A1786844609651%2C%22e%22%3A1818380611912%7D%2C%22mHFS_counter%22%3A%7B%22v%22%3A%2265%22%2C%22e%22%3A1818380602487%7D%2C%22mHFS_session_counter%22%3A%7B%22v%22%3A%2210%22%2C%22e%22%3A1818380602487%7D%2C%22mHFS_ga4%22%3A%7B%22v%22%3A%223e9ee76f-b930-4824-ba0a-119abe9df101%22%2C%22e%22%3A1818380602487%7D%2C%22mHFS_let%22%3A%7B%22v%22%3A%221786844602487%22%2C%22e%22%3A1818380602487%7D%2C%22mHFS_ga4sid%22%3A%7B%22v%22%3A%22611987749%22%2C%22e%22%3A1786846402487%7D%7D',
	}
	
	headers = {
	    'authority': 'leofame.com',
	    'accept': '*/*',
	    'accept-language': 'ar-EG,ar;q=0.9,en-US;q=0.8,en;q=0.7',
	    'content-type': 'application/x-www-form-urlencoded',
	    'origin': 'https://leofame.com',
	    'referer': 'https://leofame.com/ar/free-tiktok-followers',
	    'user-agent':str(ua()),
	}
	
	params = {
	    'api': '1',
	}
	
	data = {
	    'token':token_folo,
	    'timezone_offset': 'Asia/Riyadh',
	    'timezone_offset_2': 'abcd',
	    'free_link':url_users,
	}
	
	response = requests.post('https://leofame.com/ar/free-tiktok-followers', params=params, cookies=cookies, headers=headers, data=data).text
	if "success" in response:
		print('{F} تم رشق 🟢 ')
	else:
		print(f' {Z} فشل بالرشق 🔴')	
		
if chooes == 4:
	exit(' Exit [<<• ~ •>>]')
