# -*- coding: utf-8 -*-
"""
Created on Thu Jun  4 15:26:46 2026

@author: user
"""

# 綜合練習

menu = {"珍珠奶茶":60, "宇宙紅茶":30, "流星綠茶":35}
order = ["珍珠奶茶", "珍珠奶茶", "宇宙紅茶"]
#set1 = set({1, 2, 3})
#print(type(set1))

# mission 1
#order_set = set(order)
print(f'顧客總共點了 {len(set(order))} 種不同的飲料')

# mission 2
print(f'訂單中第一杯飲料是{order[0]}，價格為 {menu[order[0]]} 元')

# mission 3
total = 0

for i in range(len(order)):
    total += menu[order[i]]

pay = int(input("請輸入支付金額："))
print(f"找零：{pay - total}")