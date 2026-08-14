# -*- coding: utf-8 -*-
"""
Created on Thu Jun  4 11:24:23 2026

@author: user
"""

# 輸入
name = input("請輸入名字：")
powder = float(input("請輸入粉末數："))

# 計算
potion_ml = 150 + powder * 2.5
beaker = int(potion_ml // 100)
tube = potion_ml % 100

# 輸出
print("嗨，" + name + "巫師！調配報告如下：")
print("調配出的藥水總量為：" + str(potion_ml) + " 毫升。")

# print("你需要準備：" + str(beaker) + " 瓶大燒杯。")
print(f"你需要準備： {int(potion_ml // 100)} 瓶大燒杯。")
# print("剩下不滿一瓶的 " + str(tube) + " 毫升，請裝在小試管中。")
print(f"剩下不滿一瓶的 {potion_ml % 100} 毫升，請裝在小試管中。")