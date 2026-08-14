# -*- coding: utf-8 -*-
"""
Created on Mon Jun 15 10:14:31 2026

@author: user
"""


# =============================================================================
# 課堂即時練習 2-2-3：商品折扣等級計算 > 任務描述：請撰寫程式輸入商品單價。單價5000 以上打
#  8 折；3000 以上打 9 折；其餘不打折。最後印出「折扣後單價」。
# =============================================================================

try:
    price = int(input('請輸入商品單價 :\t'))
    
except ValueError:
    print('\n輸入格式錯誤 ! 系統將預設為 0 。')
    price = 0
    

if price >= 5000 :
    discount_price = price * 0.8
    
elif price >= 3000 :
    discount_price = price * 0.9
    
else:
    discount_price = price

print(f'商品原價 : {price} 元')
print(f'\n折扣後單價 : {int(discount_price) : .1f} 元')


