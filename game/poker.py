# -*- coding: utf-8 -*-
"""
Created on Thu Jul  9 09:40:37 2026

@author: user
"""

from random import choice

def poker() :
    color = ["S","H","D","C"]
    
    number = [1,2,3,4,5,6,7,8,9,10,"J","Q","K"]
    
    return choice(color)+str(choice(number))