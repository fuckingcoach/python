# -*- coding: utf-8 -*-
"""
Created on Fri Aug  7 15:45:44 2026

@author: user
"""

import requests
from bs4 import BeautifulSoup
import re

def grabber(index,pattern):    
    # 1. 目標網址
    url=f"https://www.ptt.cc/bbs/movie/index{index}.html"
    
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
            titles = soup.find_all("div", class_="title")
            
            if titles:
                for t in titles:
                    a_tag = t.find("a")
                    if a_tag:
                        title_text = a_tag.text.strip()
                        if re.match(pattern, title_text):
                            fix_text = re.sub(r"^\[\s*([\w\u4e00-\u9fa5]+)\s*\]", r"[\1]", title_text)
                            print(fix_text)
                    # else:
                        # print("查無文章")
            else:
                print(f"請求失敗，錯誤代碼：{response.status_code}")
    except Exception as error:
        print(f"網路連線發⽣異常：{error}")


if __name__ == "__main__":
    index = 10950
    
    pattern = r"\[.*好雷\]"
    
    for i in range(0,59):
        grabber(index + i,pattern)
    


