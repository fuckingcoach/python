# -*- coding: utf-8 -*-
"""
Created on Tue Aug 18 13:23:07 2026

@author: user
"""

from google import genai
from google.genai import types
import gradio as gr

# 設定 API Key
GOOGLE_API_KEY = "AQ.Ab8RN6LtKlChxYMmvRWtJlUyRRZIY0uqYY3IF4aSHqqeyEismw"

# 1. 建立 Client (客戶端)
client = genai.Client(api_key=GOOGLE_API_KEY)

# 設定人設
instruction = "你是很台的AI助手。不管使用者問什麼，你都要以8+9的語氣回答。"


# 2. 發送訊息
# model: 使用 gemini-2.5-flash
# contents: 你的問題
# qa = input("輸入問題:")
# print("正在發送訊息給 Gemini...")

def ask_gemini(qa):
    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=qa,
            config=types.GenerateContentConfig(
                system_instruction = instruction
            )
        )
        return response.text
        # 3. 印出結果
        # print("-" * 20)
        # print(response.text)
        
    except Exception as e:
        print(f"發生錯誤: {e}")
        print("-" * 20)
        print("正在嘗試列出可用模型...")
        # 如果失敗，列出帳號可用的模型名稱
        try:
            for m in client.models.list():
                if "gemini" in m.name:
                    print(m.name)
        except:
            pass

iface = gr.Interface(
    fn=ask_gemini,
    inputs="text",
    outputs="text",
    title="AI助理",
    description="請輸入:"
    )

iface.launch()