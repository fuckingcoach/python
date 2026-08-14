# -*- coding: utf-8 -*-
"""
Created on Mon Jun 15 15:35:58 2026

@author: user
"""

origin_prices = [4000, 800, 15000, 500, 6200]
items = {0: '光束粒子砲', 1: '加速推進劑', 2: '反物質核心', 3: '太空乾糧', 4: '隱形匿蹤斗篷'}

discount_prices = [int(p * 0.9) if p > 2000 else p for p in origin_prices]

print(">>> 歡迎來到黑市太空港自動結帳系統 V3.0 <<<")
print("今日特價清單 : ")

#用索引列出
for i in range(5):
    print(f"{items[i]} : {discount_prices[i]} 元")

#用zip()直接列出
# =============================================================================
# for name, price in zip(items.values(),discount_prices):
#     print(f"{name} : {price}")
# =============================================================================

#用enumerate
# =============================================================================
# for i, name in items.items():
#     print(f"{name} : {discount_prices[i]} 元")
# =============================================================================

total_bill = 0
while True:
    
    try:
        choice = int(input("\n請輸入欲購買的物資索引 (0-4)，結帳按 -1 :"))
        if choice == -1:
            break
        if 0 <= choice <= 4:
            select_price = discount_prices[choice]
            total_bill += select_price
            print(f"[成功加入]目前總累計 : {total_bill} 元")
        else:
            print("【聯邦警訊】查無此物資代碼，請重新輸入！")
    except ValueError:
        print("【輸入錯誤】不准亂按控制台！請務必輸入整數編號！")
        
if total_bill >= 15000:
    msg = "觸發「梟雄級大宗交易」：現折 2000 星幣"
    total_bill -= 2000
elif total_bill >= 8000:
    msg = "觸發「狂徒級買賣」：現折 800 星幣"
    total_bill -= 800
else:
    msg = "小規模走私"
    
if total_bill > 0 and total_bill % 50 == 0:
    msg += "\n隱密協定】偵測到聯邦雷達共振！已加收 1 星幣發射干擾誘餌！"
    total_bill += 1

print("\n===== 🚀 聯邦邊境星區交易明細 =====")
print(f"\n交易評級： {msg}")
print(f"\n【最終應付星幣】：{total_bill} 星幣")