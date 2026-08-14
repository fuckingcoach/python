# -*- coding: utf-8 -*-
"""
Created on Thu Jul  9 08:59:43 2026

@author: user
"""
import random

status = ["剪刀" , "石頭", "布"]


def figure_guess():
    return random.choice(status)

if __name__ == "__main__" :
    print(figure_guess())
else :
    print('我是被引用的模組')