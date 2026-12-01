import requests
import time
from bs4 import BeautifulSoup
p = '1'
def parcer(p):
    cookies = {
        'ouid': 'snyBEmsD58Yh98LSHGklAg==',
        'referral': 'admitad%3Ae6d7fdf5231666b5b62d638002c174db',
    }

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'ru-BY,ru-RU;q=0.9,ru;q=0.8,en-US;q=0.7,en;q=0.6',
        'cache-control': 'max-age=0',
        'priority': 'u=0, i',
        'referer': 'https://catalog.onliner.by/?utm_source=admitad&utm_medium=cpa&utm_campaign=1835964&utm_term=2117517&adclid=e6d7fdf5231666b5b62d638002c174db&gad_source=1',
        'sec-ch-ua': '"Chromium";v="158", "Not.A/Brand";v="24", "Google Chrome";v="158"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36',
    }

    params = {
        'volume_dram[from]': '4gb',
        'volume_dram[to]': '4gb',
        'page': p,
    }

    response = requests.get('https://catalog.onliner.by/dram', params=params, cookies=cookies, headers=headers)
    print("Статус ответа:", response.status_code)
    soup = BeautifulSoup(response.text, "html.parser")
    if soup.title:
        print("Заголовок вкладки:", soup.title.text)
    else:
        print("Заголовок вкладки: не найден")
    for card in cards:
        a = card.find("url")
        b = card.find("price")
        print(card[a:])
    return None
for p in range(10):
    parcer(p)
    p = p + 1
    time.sleep(5.0)
p = 0


