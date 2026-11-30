import re

import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"


def fetch_html(url):
    """取得網頁 HTML，失敗時回傳 None。"""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        response.encoding = "utf-8"  # 避免 £ 符號變成亂碼（Â£）
        return response.text
    except requests.exceptions.Timeout:
        print("[錯誤] 請求逾時（超過 10 秒）")
    except requests.exceptions.RequestException as e:
        print(f"[錯誤] 無法取得網頁 -> {e}")
    return None


def parse_price(price_text):
    """從 '£51.77' 這類字串中取出數字 51.77。"""
    match = re.search(r"\d+(?:\.\d+)?", price_text)
    if match is None:
        raise ValueError(f"無法解析價格：{price_text!r}")
    return float(match.group())


def parse_books(html):
    """解析 HTML，回傳 [{'title': ..., 'price': ...}, ...]。"""
    soup = BeautifulSoup(html, "html.parser")
    books = []

    for item in soup.select("article.product_pod"):
        link = item.select_one("h3 a")
        price_tag = item.select_one("p.price_color")
        if link is None or price_tag is None:
            continue  # 結構不完整的項目直接略過

        books.append({
            "title": link["title"],  # title 屬性才是完整書名
            "price": parse_price(price_tag.get_text(strip=True)),
        })
    return books


def main():
    html = fetch_html(URL)
    if html is None:
        return

    books = parse_books(html)
    if not books:
        print("沒有擷取到任何書籍，網頁結構可能已改變。")
        return
    '''
    print(f"{'書名':<60}價格")
    print("-" * 70)
    for book in books:
        print(f"{book['title']:<60}£{book['price']:.2f}")

    total = len(books)
    average = round(sum(b["price"] for b in books) / total, 2)
    most_expensive = max(books, key=lambda b: b["price"])
    cheapest = min(books, key=lambda b: b["price"])

    print("-" * 70)
    '''
    print(f"書籍總數：{total} 本")
    print(f"平均價格：£{average:.2f}")
    print(f"最高價格：{most_expensive['title']}：£{most_expensive['price']:.2f}")
    print(f"最低價格：{cheapest['title']}：£{cheapest['price']:.2f}")


if __name__ == "__main__":
    main()