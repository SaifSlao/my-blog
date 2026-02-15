import httpx
import asyncio
import os

# ==========================================
# 🛑 ضع البيانات التي نسختها من الصورة هنا
# ==========================================
MY_COOKIE = 'passport_csrf_token=6c5b055894c5b7d4fc95690a8f2dd146; passport_csrf_token_default=6c5b055894c5b7d4fc95690a8f2dd146; multi_sids=7528156692699202576%3A6645dfd497150e63e7a81795afbcbc1a; cmpl_token=AgQYAPOn_hfkTtK4R4wHweIdKfPxw-J5VL-WLGCh_x4; passport_auth_status=da2d6fa559745bfe63db2469edd2ad9b%2C; passport_auth_status_ss=da2d6fa559745bfe63db2469edd2ad9b%2C; sid_guard=6645dfd497150e63e7a81795afbcbc1a%7C1771068175%7C15552000%7CThu%2C+13-Aug-2026+11%3A22%3A55+GMT; uid_tt=556b9c5ea50dbd09bcef3e08e750e9729b88217fc4de637a25213122085b7e31; uid_tt_ss=556b9c5ea50dbd09bcef3e08e750e9729b88217fc4de637a25213122085b7e31; sid_tt=6645dfd497150e63e7a81795afbcbc1a; sessionid=6645dfd497150e63e7a81795afbcbc1a; sessionid_ss=6645dfd497150e63e7a81795afbcbc1a; tt_session_tlb_tag=sttt%7C2%7CZkXf1JcVDmPnqBeVr7y8Gv_________5a1OtJuid29o4DfnWYGSv5szgD3Nu7ckBuSYCH1My15Y%3D; sid_ucp_v1=1.0.1-KDQ0OTFkMzY2NGY4ZTM5OTQ0OGJhNzkyMGEyMWQyNmQxNzc1N2I5NzUKIQiQiMPOhNTYvGgQj7bBzAYYswsgDDDYxeXDBjgIQBJIBBADGgJteSIgNjY0NWRmZDQ5NzE1MGU2M2U3YTgxNzk1YWZiY2JjMWEyTgogk6euoAua4xnHFeEJk0PiMT8sB07pd3-Z6M-r_RZNZJwSIP9FjEpK7gU94EWpjK1kzF5H1aWE09idyKAKPNW-OvpmGAQiBnRpa3Rvaw; ssid_ucp_v1=1.0.1-KDQ0OTFkMzY2NGY4ZTM5OTQ0OGJhNzkyMGEyMWQyNmQxNzc1N2I5NzUKIQiQiMPOhNTYvGgQj7bBzAYYswsgDDDYxeXDBjgIQBJIBBADGgJteSIgNjY0NWRmZDQ5NzE1MGU2M2U3YTgxNzk1YWZiY2JjMWEyTgogk6euoAua4xnHFeEJk0PiMT8sB07pd3-Z6M-r_RZNZJwSIP9FjEpK7gU94EWpjK1kzF5H1aWE09idyKAKPNW-OvpmGAQiBnRpa3Rvaw; store-idc=alisg; store-country-code=iq; store-country-code-src=uid; tt-target-idc=alisg; tt-target-idc-sign=dihmBQJa40hcU4tMipuuw8yT3dJJff4Ef06NGGxdZGFpdX3ZOMNndJ5eZcwKpz_6xTnTDxk6jP5oWr9WeKkFnSvDnB1V5kCKcVhXfSNNAVEkI4R9DGFNGxeL9cG0GpkAqig8lc784NZdwyCpkeDSCH26DJKnxlHAh3gnU5C8GkPCsWm0_xVsXhdaVyCfh9n-0vI-cbCpJKdzJxCqG2MFYKHCJFr9g-76qhD4zqxpdfPZ1-nFd3KPQuHmoZauIBYCupwbejjLtmlWQeB2kSjL4b8C7rcmGRoWUbK2jGp6VulcCi4n-ZWEv8xArYQf0KIFhwrfckmioY8RnI-3gS8_XhrJSgs2R6-3ymyZzxXY5D7yBkIMozFMhnABQbTTLAppaiHKeTpeqyQ4zI0QAWtE4zB9nZqe9uFLQrD1mTsB9ypU0dQso7HlrmfCb2cz5G-Rez3YENoAOhBqDPpJlTxqyQY5DMiLFDetYB7enUYLaNKFGAhwePI_EOv_SU9FlaKq; last_login_method=google; tt_chain_token=tOFTh+6s0q3WU28NXBrXwQ==; tt_ticket_guard_has_set_public_key=1; tt_csrf_token=Wq5Wf9IX-QBn2pAZzu314f90tbosHFn4f-zY; s_v_web_id=verify_mlm8ogz3_ZCztgl0T_RYm5_4vMa_BoXk_dz108VcQ23qQ; store-country-sign=MEIEDAGhfxJX9NVMMX0hkQQglyzjUYTA70Q4DjDjXJ3iHPMUmchEZtuMDY0WAuk9ZHEEEI6iHAl7Mc8HfH8OHROhD9E; passport_fe_beating_status=false; tiktok_webapp_theme_source=light; tiktok_webapp_theme=light; perf_feed_cache={%22expireTimestamp%22:1771239600000%2C%22itemIds%22:[%227604149447437700374%22%2C%227603375755594190087%22]}; ttwid=1%7CUTucGDl0o0pjzpCxWNxAmPFXRP5Lef4oDge4P2U2PYw%7C1771068912%7C6d6838ea628dd80b2bc06454fe2143140ca27521a048a6e41a17959ca1839a2d; odin_tt=b6e8144b7645ff3188694642a918f45c0a52818eb1c188b62b70efa575ac976fc268a3a1f6a5bbd8382c31cd1970737e11d10e0fb001fe83348c69e014dbd412; msToken=BaA_PU1TED3ubQH6NKBKi6dTEbPXpTW_W44ltE08I8Isvbwcny5ln13roS-wIJqUbtjTUpymNOehoNNFET-goIe08yjd5zmi31U2Gqc-qOuqLZ3TYpYOUrHXxyKO-ycUAR1e0kU5qJWfFg==; msToken=m5nxnIMZm1IedV16WZ2G25HP8_Mq16V3c3sQQMSNQMt5KaE7lgEKI5CCBnBVqWSKJdP6lQAurxinUyrdAFpLkJAnUQv9m19IVP2pKdWAjkWVK-1o2YT-3wFAQ6fl2p8vZOr1HabO-u9tHdtJzTyrx_XQ4Q=='
CSRF_TOKEN = 'Wq5Wf9IX-QBn2pAZzu314f90tbosHFn4f-zY'
TARGET_USER = 'xlllli' # اليوزر الذي يظهر في صورتك الأخيرة
# ==========================================

class TikTokFinalHunter:
    def __init__(self):
        self.check_url = f"https://www.tiktok.com/api/uniqueid/check/?unique_id={TARGET_USER}"
        self.claim_url = "https://www.tiktok.com/api/uniqueid/update/"
        self.headers = {
            'user-agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Mobile Safari/537.36',
            'cookie': MY_COOKIE,
            'tt-csrf-token': CSRF_TOKEN,
            'accept': 'application/json, text/plain, */*',
            'referer': 'https://www.tiktok.com/tiktokstudio/upload',
            'x-requested-with': 'XMLHttpRequest'
        }

    async def claim(self, client):
        try:
            data = {"unique_id": TARGET_USER}
            r = await client.post(self.claim_url, data=data, headers=self.headers)
            if r.status_code == 200:
                print(f"\n✨ [MABROOK] تم قنص اليوزر بنجاح: @{TARGET_USER}")
                os.system('termux-vibrate -d 2000')
                return True
        except: pass
        return False

    async def start(self):
        print(f"🚀 المحرك يعمل.. الهدف: @{TARGET_USER}")
        async with httpx.AsyncClient(http2=True) as client:
            attempt = 0
            while True:
                attempt += 1
                try:
                    resp = await client.get(self.check_url, headers=self.headers)
                    if resp.status_code == 200:
                        if resp.json().get('status_code') == 0:
                            print("\n🎯 اليوزر سقط! جاري القنص...")
                            if await self.claim(client): break
                        else:
                            print(f"\r[محاولة {attempt}] لا يزال مشغولاً.. نبض الصيد مستمر..", end="")
                    await asyncio.sleep(0.4) # سرعة الصيد المثالية
                except:
                    await asyncio.sleep(1)

if __name__ == "__main__":
    os.system('clear')
    asyncio.run(TikTokFinalHunter().start())
