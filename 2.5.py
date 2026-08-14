# -*- coding: utf-8 -*-
"""
Created on Mon Jun 15 14:54:11 2026

@author: user
"""

#預處理：會員特惠價計算
original_prices = [1500, 800, 3200, 450, 2100]
member_prices = [int(p * 0.85) if p > 1000 else p for p in original_prices]
print(f">>> 歡迎光臨! 今日特價菜單 : {member_prices}")
total_bill = 0

# 2. 互動選購迴圈
while True:
    
    try:
        choice = int(input("\n請輸入購買商品索引 (0-4)，結帳按 -1 :"))
        if choice == -1:
            break
        if 0 <= choice <= 4:
            selected_price = member_prices[choice]
            total_bill += selected_price
            print(f"[成功加入]目前總累計 : {total_bill} 元")
        else:
            print("[警告]無此編號，請重新輸入 0~4 之間的數字。")
    except ValueError:
        print("[輸入錯誤]請務必輸入整數編號!")
        
# 3. 結帳折扣階梯
if total_bill >= 5000:
    total_bill -= 500
    msg = "套用滿 5000 折 500周年慶優惠"
elif total_bill >= 3000:
    total_bill -= 200
    msg = "套用滿 3000 折 200周年慶優惠"
else:
    msg = "未達額外加碼門檻"
    
print("\n===== 最終結帳明細 =====")
print(f"優惠狀態:{msg}")
print(f"[實付總金額] : {total_bill} 元")

