# taiwan_fin_crawler/sources/mops_announcements.py
import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def fetch_mops_announcements(date=None):
    """抓取台灣上市公司公告（公開資訊觀測站）"""
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")

    url = "https://mops.twse.com.tw/mops/web/t05st01"
    payload = {
        "TYPEK": "sii",
        "year": str(int(date[:4]) - 1911),
        "month": date[5:7],
        "day": date[8:10],
        "step": "1",
    }

    r = requests.post(url, data=payload)
    r.encoding = "utf-8"
    soup = BeautifulSoup(r.text, "html.parser")

    rows = []
    for tr in soup.select("table tr")[1:]:
        td = [x.text.strip() for x in tr.find_all("td")]
        if len(td) > 3:
            rows.append(td)

    if not rows:
        return pd.DataFrame()

    df = pd.DataFrame(rows, columns=["公司代號", "公司名稱", "主旨", "說明"])
    df["日期"] = date
    df["來源"] = "MOPS"
    return df
