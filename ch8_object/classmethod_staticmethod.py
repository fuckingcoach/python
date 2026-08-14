# -*- coding: utf-8 -*-
"""
Created on Fri Jul 24 10:51:23 2026

@author: user
"""

class Animal():
    total_animals = 0
    def __init__(self):
        Animal.total_animals += 1
    
    @classmethod
    def show_animals(cls):
        return cls.total_animals
    
    @staticmethod
    def show_public():
        return '歡迎光臨動物園'
    
print(Animal.show_public())    
    
a = Animal()
print(f'目前有{a.show_animals()}隻動物')

b = Animal()
print(f'目前有{b.show_animals()}隻動物')


c = Animal()
print(f'目前有{c.show_animals()}隻動物')
