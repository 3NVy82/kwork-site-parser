import argparse
import csv
import sys
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}

DEFAULT_URL = "http://books.toscrape.com/catalogue/page-{}.html"


def fetch_page(url: str, retries: int = 3, timeout: int = 10) -> str | None:
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, headers=HEADERS, timeout=timeout)
            response.raise_for_status()
            return response.text
        except requests.RequestException as exc:
            print(f"[warn] attempt {attempt}/{retries} failed for {url}: {exc}")
            time.sleep(1.5)
    return None


def parse_page(html: str, base_url: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    items: list[dict] = []

    for card in soup.select("article.product_pod"):
        title_el = card.select_one("h3 a")
        price_el = card.select_one("p.price_color")
        if not title_el or not price_el:
            continue

        title = title_el.get("title") or title_el.get_text(strip=True)
        price = price_el.get_text(strip=True)
        href = title_el.get("href", "")
        link = urljoin(base_url, href)

        items.append({"name": title, "price": price, "link": link})

    return items


def scrape(start_url: str, pages: int = 3) -> list[dict]:
    all_items: list[dict] = []

    for page in range(1, pages + 1):
        url = start_url.format(page) if "{}" in start_url else start_url
        print(f"[info] fetching {url}")

        html = fetch_page(url)
        if html is None:
            print(f"[warn] page {page} skipped (no response)")
            break

        page_items = parse_page(html, url)
        print(f"[info] page {page}: {len(page_items)} items")
        all_items.extend(page_items)

        if page < pages:
            time.sleep(1)

    return all_items


def save_csv(items: list[dict], path: str) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "price", "link"])
        writer.writeheader()
        writer.writerows(items)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scrape product cards (name, price, link) into CSV."
    )
    parser.add_argument("--url", default=DEFAULT_URL, help="URL template, use {} for page number")
    parser.add_argument("--pages", type=int, default=3, help="number of pages to scrape")
    parser.add_argument("--out", default="products.csv", help="output CSV path")
    args = parser.parse_args()

    items = scrape(args.url, args.pages)
    if not items:
        print("[error] nothing scraped", file=sys.stderr)
        return 1

    save_csv(items, args.out)
    print(f"[done] saved {len(items)} items to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())