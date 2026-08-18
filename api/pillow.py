# -*- coding: utf-8 -*-
"""
Created on Tue Aug 18 09:02:28 2026

@author: user
"""

import gradio as gr


import requests
# =============================================================================
# from PIL import Image
# from io import BytesIO
# =============================================================================

def choose(choice):
    img_url = None
    
    if choice == '狗 (Dog)':
        # 取得API回傳的圖片網址
        response = requests.get('https://dog.ceo/api/breeds/image/random')
        img_url = response.json()['message']
    elif choice == '貓 (Cat)':
        response = requests.get('https://api.thecatapi.com/v1/images/search')
        img_url = response.json()[0]['url']
    else:
        return None
    
    return img_url
# =============================================================================
#     if img_url:
#         # 下載圖片資料
#         img_response = requests.get(img_url)
#         
#         # 使用pillow 打開並顯示
#         img = Image.open(BytesIO(img_response.content))
# =============================================================================

demo = gr.Interface(
    fn=choose,
    inputs=gr.Radio(['狗 (Dog)', '貓 (Cat)'], label="請選擇你喜歡的動物"),
    outputs=gr.Image(),
    title="隨機貓狗圖片產生器",
    description="請選擇!"
    )

demo.launch()