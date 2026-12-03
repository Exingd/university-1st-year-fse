import requests
import time
from bs4 import BeautifulSoup
import json
p = '1'
minprice = 10000
minurl = " "
def parcer(p, minprice, minurl):
    cookies = {
        'referral': 'admitad%3Ae6d7fdf5231666b5b62d638002c174db',
        'ouid': 'snyBEmsD58Yh98LSHGklAg8=',
    }

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'ru-BY,ru-RU;q=0.9,ru;q=0.8,en-US;q=0.7,en;q=0.6',
        'cache-control': 'max-age=0',
        'priority': 'u=0, i',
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
        'dramkit[0]': 'ddr4dimm',
        'dramkit[1]': 'regddr4dimm',
        'dramkit[2]': 'ddr4sodimm',
        'dramkit[3]': 'ddr4sodreg',
        'dramkit[operation]': 'union',
        'page': p,
    }

    response = requests.get('https://catalog.onliner.by/dram', params=params, cookies=cookies, headers=headers)
    soup = BeautifulSoup(response.text, "lxml")
    script = soup.find("script", type = "application/ld+json")
    data = json.loads(script.string)
    inf = data.get("itemListElement")
    for items in inf:
        if not isinstance(items, dict):
            continue
        item = items.get("item")
        if not isinstance(item, dict):
            continue
        offer = item.get("offers")
        if not isinstance(offer, dict):
            continue
        price = offer.get("price")
        if price is None:
            continue
        try:
            price = float(price)
        except ValueError:
            continue
        url = offer.get("url")
        if price < minprice:
            minprice = price
            minurl = url
    return minprice, minurl
for i in range(10):
    parcer(p, minprice, minurl)
    tuple = parcer(p, minprice, minurl)
    minprice = tuple[0]
    minurl = tuple[1]
    p = str(int(p) + 1)
    time.sleep(1.5)
print(f"Ссылка: {minurl}\nЦена: {minprice} BYN")
    

