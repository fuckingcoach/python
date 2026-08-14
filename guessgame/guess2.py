# -*- coding: utf-8 -*-
"""
Created on Thu Jul  9 10:41:50 2026

@author: user
"""

from .guess1 import figure_guess

guessdic = {"剪刀" : 0, "石頭" : 1 , "布" : 2}

def run() :
    player = input("請出拳  :  ")
    vplay = guessdic.get(player)
    
    computer = figure_guess()
    vcom = guessdic[computer]
    
    print(f"電腦  :  {computer}")
    
    judge = (vplay-vcom+3)%3
        
    if judge == 1 :
        print("你贏了")
    elif judge == 0 :
        print("平手")
    else:
        print("你輸了")