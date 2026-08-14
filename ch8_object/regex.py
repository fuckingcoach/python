# -*- coding: utf-8 -*-
"""
Created on Fri Aug  7 09:09:48 2026

@author: user
"""

import re

num = input('請輸入你的統一編號:')

num_pattern = r"^\d{8}$"

result = re.match(num_pattern, num)

if result :
    print(f"{num}\n格式正確")
else:
    print(f"{num}\n格式錯誤")
