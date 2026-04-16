import requests
from bs4 import BeautifulSoup
from db import save_movie
from utils import log_info, log_error, send_email

def crawl():
    url = "https://movie.douban.com/top250"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    try:
        resp = requests.get(url, headers=headers)
        soup = BeautifulSoup(resp.text, "html.parser")
        items = soup.find_all("div", class_="item")

        count = 0
        for item in items:
            title = item.find("span", class_="title").text
            rating = item.find("span", class_="rating_num").text

            save_movie(title, rating)
            count += 1

        log_info(f"抓取完成，共抓取 {count} 部电影")
        send_email("爬虫完成", f"成功抓取{count}条数据")

    except Exception as e:
        log_error(f"抓取失败：{str(e)}")
        send_email("爬虫异常", str(e))

if __name__ == '__main__':
    crawl()
