# -*- coding: utf-8 -*-
"""
Created on Thu Jul  9 09:02:20 2026

@author: user
"""

from guessgame import guess2

print("猜拳遊戲開始\n")

if __name__ == '__main__' :
    for i in range(3):
        guess2.run()
else :
    print("我不是獨立執行的PYTHON程式")