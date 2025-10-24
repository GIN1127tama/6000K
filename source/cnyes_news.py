# taiwan_fin_crawler/sources/cnyes_news.py
import requests
import pandas as pd
from datetime import datetime

def fetch_cnyes_news(limit=20):
    """抓取鉅亨網最新財經新聞"""
    url = "https://api.cnyes.com/media/api/v1/newslist/category/headline?limit={}".format(limit)
    r = requests.get(url)
    data = r.json()["items"]["data"]

    news_list = []
    for d in data:
        news_list.append({
            "標題": d["title"],
            "摘要": d["content"],
            "連結": "https://news.cnyes.com/news/id/" + str(d["newsId"]),
            "日期": datetime.fromtimestamp(d["publishAt"]).strftime("%Y-%m-%d %H:%M:%S"),
            "來源": "Cnyes"
        })

    return pd.DataFrame(news_list)
