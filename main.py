import random
import string
import threading
import tls_client


class DiscordJoinerPY:
    def __init__(self):
        self.client = tls_client.Session(
            client_identifier="chrome132",
            random_tls_extension_order=True,
        )
        self.tokens = []
        self.done_event = threading.Event()
        self.check()

    def headers(self, token: str):
        headers = {
            "authority": "discord.com",
            "accept": "*/*",
            "accept-language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
            "authorization": token,
            "content-type": "application/json",
            "origin": "https://discord.com",
            "referer": "https://discord.com/channels/@me",
            "sec-ch-ua": '"Not A(Brand";v="8", "Chromium";v="132", "Google Chrome";v="132"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Windows"',
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36",
            "x-context-properties": "eyJsb2NhdGlvbiI6IkpvaW4gR3VpbGQiLCJsb2NhdGlvbl9ndWlsZF9pZCI6IjExMDQzNzg1NDMwNzg2Mzc1OTEiLCJsb2NhdGlvbl9jaGFubmVsX2lkIjoiMTEwNzI4NDk3MTkwMDYzMzIzMCIsImxvY2F0aW9uX2NoYW5uZWxfdHlwZSI6MH0=",
            "x-debug-options": "bugReporterEnabled",
            "x-discord-locale": "ko",
            "x-super-properties": "eyJvcyI6IiIsImJyb3dzZXIiOiJDaHJvbWUiLCJkZXZpY2UiOiIiLCJzeXN0ZW1fbG9jYWxlIjoia28tS1IiLCJoYXNfY2xpZW50X21vZHMiOmZhbHNlLCJicm93c2VyX3VzZXJfYWdlbnQiOiJNb3ppbGxhLzUuMCAoWDExOyBDck9TIHg4Nl82NCAxNDU0MS4wLjApIEFwcGxlV2ViS2l0LzUzNy4zNiAoS0hUTUwsIGxpa2UgR2Vja28pIENocm9tZS8xMzIuMC4wLjAgU2FmYXJpLzUzNy4zNiIsImJyb3dzZXJfdmVyc2lvbiI6IjEzMi4wLjAuMCIsIm9zX3ZlcnNpb24iOiIiLCJyZWZlcnJlciI6Imh0dHBzOi8vZGlzY29yZC5jb20vIiwicmVmZXJyaW5nX2RvbWFpbiI6ImRpc2NvcmQuY29tIiwicmVmZXJyZXJfY3VycmVudCI6Imh0dHBzOi8vd3d3Lmdvb2dsZS5jb20vIiwicmVmZXJyaW5nX2RvbWFpbl9jdXJyZW50Ijoid3d3Lmdvb2dsZS5jb20iLCJzZWFyY2hfZW5naW5lX2N1cnJlbnQiOiJnb29nbGUiLCJyZWxlYXNlX2NoYW5uZWwiOiJzdGFibGUiLCJjbGllbnRfYnVpbGRfbnVtYmVyIjo0MzgzMTAsImNsaWVudF9ldmVudF9zb3VyY2UiOm51bGwsImNsaWVudF9sYXVuY2hfaWQiOiJkNGVlZjIwMi1iNDlkLTRkMmItYjRlOS1mMmNhZTRlNGI0OGUiLCJsYXVuY2hfc2lnbmF0dXJlIjoiYjUxOTI1MjctYTAyMS00MDdmLTk2MzItZTk5YjVhM2Y0MDZlIiwiY2xpZW50X2hlYXJ0YmVhdF9zZXNzaW9uX2lkIjoiYjVlMmExNTMtOTIwMC00NmJiLTkyZjYtOGVkZjg0MjI2OTgwIiwiY2xpZW50X2FwcF9zdGF0ZSI6ImZvY3VzZWQifQ==",
        }
        return headers

    def get_cookies(self, proxy=None):
        cookies = {}
        try:
            response = self.client.get("https://discord.com")
            for cookie in response.cookies:
                if cookie.name.startswith("__") and cookie.name.endswith("uid"):
                    cookies[cookie.name] = cookie.value
        except:
            pass
        return cookies

    def accept_invite(self, token: str, invite: str, proxy_: str = None):
        try:
            payload = {
                "session_id": "".join(
                    random.choice(string.ascii_lowercase) + random.choice(string.digits)
                    for _ in range(16)
                ),
            }

            response = self.client.post(
                url=f"https://discord.com/api/v10/invites/{invite}",
                headers=self.headers(token),
                json=payload,
                cookies=self.get_cookies(),
            )
            res_json = response.json()
            if response.status_code == 200:
                print(f"\033[38;5;247m[\033[38;5;205mAzure Joiner\033[38;5;247m] {token[:38]} JOINED")
            elif response.status_code == 401:
                print(f"\033[38;5;247m[\033[38;5;205mAzure Joiner\033[38;5;247m] {token[:38]} FAILED")
            elif response.status_code == 400 and res_json.get("captcha_key"):
                print(f"\033[38;5;247m[\033[38;5;205mAzure Joiner\033[38;5;247m] {token[:38]} CAPTCHA")
            else:
                pass
        except:
            print(f"{response.status_code}")

    def check(self):
        self.load_tokens()

    def load_tokens(self):
        with open("./input/tokens.txt") as f:
            self.tokens = [line.strip() for line in f if line.strip()]

    def start(self):
        print("""
\033[38;5;205m    ___                           ______            __    
\033[38;5;205m   /   |____  __  __________     /_  __/___  ____  / /____
\033[38;5;211m  / /| /_  / / / / / ___/ _ \     / / / __ \/ __ \/ / ___/
\033[38;5;218m / ___ |/ /_/ /_/ / /  /  __/    / / / /_/ / /_/ / (__  ) 
\033[38;5;255m/_/  |_/___/\__,_/_/   \___/    /_/  \____/\____/_/____/  
""")
        invite = input("\033[38;5;247m[\033[38;5;205mAzure Joiner\033[38;5;247m] \033[38;5;205mInvite\033[0m ")
        for token in self.tokens:
            threading.Thread(
                target=self.accept_invite,
                args=(token, invite),
            ).start()
        self.done_event.wait()


if __name__ == "__main__":
    joiner = DiscordJoinerPY()
    joiner.start()
