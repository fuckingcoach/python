# -*- coding: utf-8 -*-
"""
Created on Mon Jun 15 14:48:57 2026

@author: user
"""
raw_salaries = [35000, 48000, 52000,75000, 120000]

net_pay_list = [int(s * 0.95) for s in raw_salaries if s >= 50000]
print(net_pay_list)

items = ['MacBook','iPod','iPhone']
items_layout_map = {name: len(name) for name in items}
print(items_layout_map)