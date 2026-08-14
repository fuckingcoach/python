# -*- coding: utf-8 -*-
"""
Created on Thu Jul  9 15:44:23 2026

@author: user
"""

class Wizard:
    def __init__(self, name,real_name):
        self.name = name
        self.__real_name = real_name
    
    def reveal(self):
        return self.__real_name;
    
wizard = Wizard("Harry",'Harry.James.Potter')
print(wizard.name)
#print(wizard.__real_name)
print(wizard.reveal())
        