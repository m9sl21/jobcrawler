import time
import random
import logging
import requests
import pandas as pd
from bs4 import BeautifulSoup

# 日志配置
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# 目标网站：专门用于爬虫练习的公开网站
BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

OUTPUT_FILE = "data/books.csv"


def fetch_page(url):
    """请求网页并返回 HTML"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        response.encoding = response.apparent_encoding
        return response.text
    except requests.RequestException as e:
        logging.error(f"请求失败：{url}，错误：{e}")
        return None


def parse_books(html):
    """解析图书列表"""
    soup = BeautifulSoup(html, "html.parser")
    book_items = soup.select("article.product_pod")

    books = []

    for item in book_items:
        try:
            title = item.select_one("h3 a")["title"]

            price_text = item.select_one(".price_color").get_text(strip=True)
            # 去掉 £ 符号，转成数字
            price = float(price_text.replace("£", ""))

            rating_class = item.select_one(".star-rating")["class"]
            rating = rating_class[1]

            stock = item.select_one(".availability").get_text(strip=True)

            link = item.select_one("h3 a")["href"]
            book_url = "https://books.toscrape.com/catalogue/" + link

            books.append({
                "书名": title,
                "价格": price,
                "评分": rating,
                "库存状态": stock,
                "图书链接": book_url
            })

        except Exception as e:
            logging.warning(f"解析某条图书信息失败：{e}")

    return books


def clean_data(df):
    """清洗数据"""
    df = df.dropna()
    df = df.drop_duplicates(subset=["书名", "图书链接"])

    # 去除文本字段前后空格
    text_columns = ["书名", "评分", "库存状态", "图书链接"]
    for col in text_columns:
        df[col] = df[col].astype(str).str.strip()

    return df


def save_data(df):
    """保存为 CSV"""
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")
    logging.info(f"数据已保存到：{OUTPUT_FILE}")


def main():
    all_books = []

    # 抓取前 5 页，可根据需要修改
    for page in range(1, 6):
        url = BASE_URL.format(page)
        logging.info(f"正在抓取第 {page} 页：{url}")

        html = fetch_page(url)
        if html is None:
            continue

        books = parse_books(html)
        all_books.extend(books)

        # 随机延时，避免请求过快
        time.sleep(random.uniform(1, 2))

    if not all_books:
        logging.warning("没有抓取到数据，请检查网络或网页结构。")
        return

    df = pd.DataFrame(all_books)
    df = clean_data(df)
    save_data(df)

    print(f"共抓取 {len(df)} 条图书数据。")
    print(df.head())


if __name__ == "__main__":
    main()
