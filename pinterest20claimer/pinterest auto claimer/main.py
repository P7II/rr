# made by t.me/int0str
# made by t.me/int0str
# made by t.me/int0str
import requests
import json
import random
import string
import time
import os
from colorama import init, Fore
from bs4 import BeautifulSoup
import secrets
import uuid
import base64
from datetime import datetime
import sys

init(autoreset=True)

CONFIG_FILE = "config.json"

def load_config():
    default_config = {
        "pinterest_sess": "",
        "webhook_url": ""
    }
    
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                config = json.load(f)
                return config
        except:
            return default_config
    else:
        with open(CONFIG_FILE, 'w') as f:
            json.dump(default_config, f, indent=4)
        return default_config

config = load_config()

def send_webhook(username):
    webhook_url = config.get("webhook_url", "")
    
    if not webhook_url:
        return False
    
    payload = {
        "embeds": [
            {
                "title": "Username Claimed",
                "color": 0xffffff,
                "fields": [
                    {
                        "name": "** [+] User **",
                        "value": f"`@{username}`",
                        "inline": True
                    },
                    {
                        "name": "URL",
                        "value": f"[pinterest.com/{username}](https://www.pinterest.com/{username})",
                        "inline": True
                    }
                ],
                "thumbnail": {
                    "url": "https://i.pinimg.com/1200x/a7/4f/39/a74f39597e1d150e707a3c2e0d482de0.jpg"
                },
                "footer": {
                    "text": "Made by t.me/int0str",
                    "icon_url": "https://i.pinimg.com/1200x/a7/4f/39/a74f39597e1d150e707a3c2e0d482de0.jpg"
                },
                "timestamp": datetime.utcnow().isoformat()
            }
        ]
    }
    
    try:
        response = requests.post(webhook_url, json=payload, timeout=10)
        return response.status_code in [200, 204]
    except:
        return False

def get_random_string(length=32):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

def get_random_base64(length=50):
    return base64.b64encode(secrets.token_bytes(length)).decode('utf-8')[:length]

def generate_csrftoken():
    return secrets.token_hex(16)

def generate_routing_id():
    return f'"{str(uuid.uuid4())}"'

def generate_b_cookie():
    random_part = get_random_base64(60)
    return f'"{random_part}"'

def generate_l_o_cookie():
    part1 = get_random_base64(40)
    part2 = get_random_base64(32)
    return f"{part1}&{part2}"

def generate_secure_s_a():
    first_part = get_random_base64(30)
    second_part = get_random_base64(40)
    return f"{first_part}+{second_part}"

def generate_g_state():
    current_time = int(time.time() * 1000)
    random_b = get_random_base64(30)
    return {
        "i_l": 0,
        "i_ll": current_time + random.randint(100000, 5000000),
        "i_e": {"enable_itp_optimization": 0},
        "i_et": current_time - random.randint(100000, 5000000),
        "i_b": random_b
    }

def claim_username(username):
    pinterest_sess_value = config.get("pinterest_sess", "")
    
    if not pinterest_sess_value:
        return False
    
    csrftoken = generate_csrftoken()
    routing_id = generate_routing_id()
    b_cookie = generate_b_cookie()
    l_o_cookie = generate_l_o_cookie()
    secure_s_a = generate_secure_s_a()
    g_state = generate_g_state()
    
    url = "https://www.pinterest.com/_/graphql/"
    
    headers = {
        'accept': 'application/json',
        'accept-language': 'en-US,en;q=0.9',
        'content-type': 'application/json',
        'origin': 'https://www.pinterest.com',
        'referer': 'https://www.pinterest.com/',
        'sec-ch-ua': '"Microsoft Edge";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
        'sec-ch-ua-mobile': '?1',
        'sec-ch-ua-model': '"Nexus 5"',
        'sec-ch-ua-platform': '"Android"',
        'user-agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Mobile Safari/537.36 Edg/147.0.0.0',
        'x-csrftoken': csrftoken,
        'x-pinterest-appstate': 'active',
        'x-pinterest-graphql-name': 'EditProfileUpdateMutation',
        'x-pinterest-pws-handler': 'www/settings.js',
        'x-pinterest-source-url': '/settings',
        'x-requested-with': 'XMLHttpRequest'
    }
    
    cookies = {
        'csrftoken': csrftoken,
        '_b': b_cookie,
        'l_o': l_o_cookie,
        '_auth': '1',
        '_pinterest_sess': pinterest_sess_value,
        '__Secure-s_a': secure_s_a,
        '_routing_id': routing_id,
        'sessionFunnelEventLogged': '1',
        'g_state': json.dumps(g_state)
    }
    
    payload = {
        "queryHash": "7f7aa5597fc53cb10b582e1d45cac2e61336be40dde57f95a9f022fb83806e81",
        "variables": {
            "input": {
                "firstName": "1",
                "lastName": "1",
                "about": "",
                "username": username,
                "impressumUrl": "",
                "websiteUrl": "",
                "additionalWebsiteUrls": [],
                "pronouns": []
            }
        }
    }
    
    try:
        response = requests.post(url, headers=headers, cookies=cookies, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            
            if result.get('data', {}).get('v3EditSettingsHandlerMutation', {}).get('v3EditSettingsHandlerResponse', {}).get('__typename') == 'V3EditSettingsHandler':
                return True
            
            if result.get('data', {}).get('v3EditSettingsHandlerMutation', {}).get('v3EditSettingsHandlerResponse', {}).get('__typename') == 'ClientError':
                error_msg = result.get('data', {}).get('v3EditSettingsHandlerMutation', {}).get('v3EditSettingsHandlerResponse', {}).get('error', {}).get('message', '')
                if 'Username already taken' in error_msg:
                    return False
            
            return False
        else:
            return False
        
    except Exception as e:
        return False

def check_username_availability(username):
    url = f"https://www.pinterest.com/{username}/"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Mobile Safari/537.36 Edg/147.0.0.0',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9',
        'Cache-Control': 'no-cache',
        'Pragma': 'no-cache'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=30, allow_redirects=False)
        
        if response.status_code == 404:
            return {"username": username, "available": True}
        
        if response.status_code == 301 or response.status_code == 302:
            location = response.headers.get('Location', '')
            if location and location != url and 'pinterest.com' in location:
                redirected_username = location.rstrip('/').split('/')[-1]
                if redirected_username != username:
                    return {"username": username, "available": True}
            return {"username": username, "available": False}
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            title_tag = soup.find('title')
            if title_tag:
                title_text = title_tag.text
                if 'Pinterest' in title_text and 'Profile' not in title_text:
                    if 'doesn\'t have a Pinterest account' in response.text:
                        return {"username": username, "available": True}
            
            meta_description = soup.find('meta', {'name': 'description'})
            if meta_description and meta_description.get('content'):
                if 'doesn\'t have a Pinterest account' in meta_description.get('content'):
                    return {"username": username, "available": True}
            
            script_tag = soup.find('script', id='__PWS_DATA__')
            if script_tag and script_tag.string:
                try:
                    data = json.loads(script_tag.string)
                    
                    page_user = data.get('context', {}).get('user', {})
                    if page_user and page_user.get('username') == username:
                        return {"username": username, "available": False}
                    
                    if page_user and page_user.get('id') and page_user.get('username') != username:
                        pass
                    
                    resources = data.get('initialReduxState', {}).get('resources', {})
                    
                    for resource_key, resource_value in resources.get('UserResource', {}).items():
                        if 'error' in resource_value:
                            error_str = str(resource_value.get('error', ''))
                            if 'User not found' in error_str or '404' in error_str:
                                return {"username": username, "available": True}
                    
                    for resource_key, resource_value in resources.get('ApiResource', {}).items():
                        if 'error' in resource_value:
                            error_str = str(resource_value.get('error', ''))
                            if 'User not found' in error_str or '404' in error_str:
                                return {"username": username, "available": True}
                    
                    if 'User not found' in response.text:
                        return {"username": username, "available": True}
                    
                except:
                    pass
            
            return {"username": username, "available": False}
        
        return {"username": username, "available": None}
        
    except Exception as e:
        return {"username": username, "available": None, "error": str(e)}

def generate_random_username(length):
    chars = string.ascii_lowercase + string.digits
    username = ''.join(random.choices(chars, k=length))
    return username

def random_check():
    os.system("cls")
    print(" ")
    length_input = input(Fore.LIGHTWHITE_EX + "[+]"+ Fore.LIGHTRED_EX + " Enter Length of the username"+ Fore.LIGHTWHITE_EX + " : ")
    
    if not length_input.isdigit():
        print(Fore.RED + "Please enter a valid number")
        time.sleep(2)
        return
    
    length = int(length_input)
    
    if length < 1 or length > 30:
        print(Fore.RED + "Length must be between 1 and 30")
        time.sleep(2)
        return
    
    available_count = 0
    
    try:
        while True:
            os.system("cls")
            username = generate_random_username(length)
            print(Fore.LIGHTWHITE_EX + f"@{username}", end=" ")
            result = check_username_availability(username)
            
            if result['available'] == True:
                available_count += 1
                print(Fore.LIGHTGREEN_EX + f"available")
                with open('hits.txt', 'a') as f:
                    f.write(f"{username}\n")
                
                print(Fore.LIGHTYELLOW_EX + f"Trying to claim...", end=" ")
                claim_result = claim_username(username)
                
                if claim_result:
                    print(Fore.LIGHTGREEN_EX + f"CLAIMED!")
                    with open('claimed.txt', 'a') as f:
                        f.write(f"{username}\n")
                    
                    send_webhook(username)
                    
                    print(Fore.LIGHTRED_EX + "\n" + "=" * 50)
                    print(Fore.LIGHTRED_EX + f"[+] USERNAME CLAIMED: @{username}")
                    print(Fore.LIGHTRED_EX + f"[+] URL : https://www.pinterest.com/{username}")
                    print(Fore.LIGHTRED_EX + "=" * 50)
                    print(Fore.LIGHTWHITE_EX + "\nPress any key to exit")
                    input()
                    sys.exit(0)
                else:
                    print(Fore.RED + f"FAILED")
            elif result['available'] == False:
                print(Fore.RED + f"taken")
            else:
                print(Fore.LIGHTYELLOW_EX + f"unknown")
            
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print(" ")
        print(Fore.LIGHTWHITE_EX + "\n Goodbye.")
        time.sleep(2)

def check_from_file():
    try:
        with open('users.txt', 'r') as f:
            usernames = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        os.system("cls")
        print(" ")
        print(Fore.RED + "users.txt file not found")
        time.sleep(2)
        return
    
    available_count = 0
    taken_count = 0
    unknown_count = 0
    
    for i, username in enumerate(usernames, 1):
        os.system("cls")
        print(" ")
        print(Fore.LIGHTWHITE_EX + f" @{username}", end=" ")
        
        result = check_username_availability(username)
        
        if result['available'] == True:
            available_count += 1
            print(Fore.LIGHTGREEN_EX + f"available", end=" ")
            with open('hits.txt', 'a') as f:
                f.write(f"{username}\n")
            claim_result = claim_username(username)
            
            if claim_result:
                print(Fore.LIGHTGREEN_EX + f"claimed")
                with open('claimed.txt', 'a') as f:
                    f.write(f"{username}\n")
                
                send_webhook(username)
                
                print(Fore.LIGHTRED_EX + "\n" + "=" * 50)
                print(Fore.LIGHTRED_EX + f"[+] USERNAME CLAIMED: @{username}")
                print(Fore.LIGHTRED_EX + f"[+] URL: https://www.pinterest.com/{username}")
                print(Fore.LIGHTRED_EX + "=" * 50)
                print(Fore.LIGHTWHITE_EX + "\nPress any key to exit")
                input()
                sys.exit(0)
            else:
                print(Fore.RED + f"FAILED")
        elif result['available'] == False:
            taken_count += 1
            print(Fore.RED + f"taken")
        else:
            unknown_count += 1
            print(Fore.LIGHTYELLOW_EX + f"unknown")
        
        time.sleep(0.1)
    
    os.system("cls")
    print(" ")
    print(Fore.LIGHTGREEN_EX + f"[+] Total checked: {len(usernames)}")
    print(Fore.LIGHTGREEN_EX + f"[+] Available: {available_count}")
    print(Fore.LIGHTGREEN_EX + f"[+] Taken: {taken_count}")
    print(Fore.LIGHTGREEN_EX + f"[+] Unknown: {unknown_count}")
    
    if available_count > 0:
        print(Fore.LIGHTGREEN_EX + f"[+] Saved to hits.txt")
    
    print(Fore.LIGHTWHITE_EX + "\n Press any key to continue")
    input()
    os.system("cls")

def main():
    if not config.get("pinterest_sess"):
        print(Fore.RED + "\nPlease configure config.json first!")
        print(Fore.WHITE + "Add your _pinterest_sess and webhook_url")
        time.sleep(5)
        return
    
    while True:
        os.system("cls")
        print(" ")
        print(Fore.LIGHTRED_EX + "           < 1 >", Fore.LIGHTWHITE_EX + "Random check + claimer")
        print(Fore.LIGHTRED_EX + "           < 2 >", Fore.LIGHTWHITE_EX + "Check from file + claimer")
        print(" ")
        choice = input(Fore.LIGHTMAGENTA_EX + "                Select Mode : " + Fore.LIGHTWHITE_EX)
        os.system("cls")
        
        if choice == '1':
            random_check()
        elif choice == '2':
            check_from_file()
        else:
            print(" ")
            print(Fore.RED + "Invalid option")
            time.sleep(1.5)
            continue
        
        break

if __name__ == "__main__":
    main()