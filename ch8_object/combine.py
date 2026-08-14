# -*- coding: utf-8 -*-
"""
Created on Fri Jul 24 09:53:38 2026

@author: user
"""

class Arm():
    def __init__(self,type,function):
        self.type = type
        self.function = function
        
class Robot():
    def __init__(self,name,arm):
        self.name = name
        self.arm = arm
        
    def show_arm(self):
        print(f'{self.name}擁有一隻{self.arm.type}的手臂，功能是{self.arm.function}')
        
arm1 = Arm('木製','BONK')
bot1 = Robot('RX-78', arm1)
bot1.show_arm()

arm2 = Arm('鐵製','舉重')
bot2 = Robot('RX-78-2', arm2)
bot2.show_arm()

        