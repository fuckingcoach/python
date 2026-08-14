# -*- coding: utf-8 -*-
"""
Created on Fri Aug  7 10:07:55 2026

@author: user
"""

import os
from datetime import datetime

def writemood():
    
    mood = input("你現在的心情怎麼樣?\t:")
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file_path = "mood_log_txt"
    
    with open(file_path, "a", encoding="utf-8", newline='') as f:
        f.write(f"今日心情:\t{mood}\n")
        f.write(f"建立時間:\t{now}\n")
        f.write("="*30)
        f.write("\n")
        
    print("心情已寫入")
    
    
if __name__ == "__main__":
    writemood()


    
    






        
    

