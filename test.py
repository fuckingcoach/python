# -*- coding: utf-8 -*-
"""
Created on Mon Jun 15 08:53:48 2026

@author: user
"""

count = int(input())

#上半段
for i in range(0,count,2):
    if (count - (i+2)) < 0:
        break
    
    for j in range((count-i-1)//2):
        print(' ',end = '')
        
    for k in range(i+1):
        print('*', end = '')
    print('')

#下半段
for i in range(count):
    
    if (count - 2*i) < 0:
        break
    for k in range(i):
        print(' ',end = '')
    for j  in range(count - 2*i):
         print('*' ,  end = '')
    print('')
