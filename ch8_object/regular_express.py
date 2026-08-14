# -*- coding: utf-8 -*-
"""
Created on Fri Jul 24 15:45:51 2026

@author: user
"""

import re

s = '123  ab 123.456 1d2.df-456'

print(s)
ans = re.findall(r'\b\d+(?:\.\d+)?\b', s)
print(ans)