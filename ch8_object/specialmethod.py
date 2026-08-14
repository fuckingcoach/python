# -*- coding: utf-8 -*-
"""
Created on Thu Jul  9 15:54:50 2026

@author: user
"""

class Animal():
    def __init__(self,name):
        self.__name = name
    def sound(self):
        pass
    def show_name(self):
        return self.__name
    def eq(self,other):
        return self.__name == other.show_name()
    
#    def __eq__(self,other):
#        return self.__name == other .show_name()
    
class Dog(Animal):
    def __init__(self, name,leg):
        super().__init__('小狗'+name)
        self.leg = leg
    def sound(self):
        return '汪汪叫'
    
d1 = Dog('小黑',4)
d2 = Dog('小白',4)
print(d1.eq(d2))
print(d2 == d2)

t = Animal('小狗小黑')
print(t.eq(d1))
print(d2 == t)