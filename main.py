from sources.mops_announcements import fetch_mops_announcements
from sources.cnyes_news import fetch_cnyes_news
from utils.db import init_db, insert_data
import pandas as pd

def main():
    init_db()

    df_mops = fetch_mops_announcements()
    df_news = fetch_cnyes_news(limit=30)

    df_mops.rename(columns={"主旨": "標題", "說明": "摘要"}, inplace=True)
    df_all = pd.concat([df_mops[["日期", "公司代號", "公司名稱", "標題", "摘要", "來源"]],
                        df_news[["日期", "標題", "摘要", "來源"]]],
                        ignore_index=True)
    insert_data(df_all)
    print(f"✅ 已儲存 {len(df_all)} 筆資料")

if __name__ == "__main__":
    main()
