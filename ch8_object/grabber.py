# -*- coding: utf-8 -*-
"""
Created on Fri Aug  7 11:12:51 2026

@author: user
"""

import requests
from bs4 import BeautifulSoup

# 1. 目標網址
url="https://www.python.org/news/"

# 設定 Header，模擬真實瀏覽器⾝分，降低被擋機率
custom_headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
try:
    # 1. 發送請求，並設定 timeout 避免無限等待
    response = requests.get(url, headers=custom_headers, timeout=10)
    # 2. 檢查 HTTP 狀態碼 (200 代表成功)
    if response.status_code == 200:
        # 3. 將 HTML 原始碼交給 BeautifulSoup
        # "html.parser" 是 Python 內建的解析引擎
        # 可改用lxml
        soup = BeautifulSoup(response.text, "lxml")
        # 4. 尋找所有具備 class="quote" 的 <ul> 標籤
        news_list = soup.find("ul", class_="list-recent-posts")
        
        if news_list:
            items = news_list.find_all("li")
            
            print(items)
            print(f"---Python 官網最新消息 ( { len(items)} 則) ---\n")
            
            for item in items:
                # 在每個區塊中進⼀步尋找⼦標籤
                #  標題在 <a> 標籤內
                title = item.find("a").text.strip()
                #  日期在 <time> 標籤內
                date = item.find("time").text.strip()

                print(f"[{date}] {title}\n")
    else:
        print(f"請求失敗，錯誤代碼：{response.status_code}")
except Exception as error:
    print(f"網路連線發⽣異常：{error}")