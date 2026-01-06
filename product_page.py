import requests

cookies = {
    'ASPSESSIONIDCWTACTBS': 'AEFJGGEDJMBNIALLPOLOGNOO',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'priority': 'u=0, i',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'none',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    # 'cookie': 'ASPSESSIONIDCWTACTBS=AEFJGGEDJMBNIALLPOLOGNOO',
}

params = {
    'CaseNumber': '99-292-U',
    'Aff': 'yes',
}

response = requests.get(
    'https://apps.apsc.arkansas.gov/olsv2/docket_search_results.asp',
    params=params,
    cookies=cookies,
    headers=headers,
)

print(response)

with open("product_page_5.html", 'w', encoding='utf-8') as f:
    f.write(response.text)