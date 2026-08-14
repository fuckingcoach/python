# -*- coding: utf-8 -*-
"""
Created on Thu Jun  4 10:49:24 2026

@author: user
"""

money = int(input("請輸入本金："))
rate = int(input("請輸入年利率(%)：")) / 100
time = int(input("請輸入存款時間（年）："))

#for i in range(time):
#    money *= (1 + rate)

money *= (1 + rate) ** time

print("存款總額為：" + str(money))