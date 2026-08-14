# -*- coding: utf-8 -*-
"""
Created on Thu Jul  9 13:28:05 2026

@author: user
"""

class Pet:
    def __init__(self, name,species):
        self.name = name
        self.species = species
        
    def  response(self):
        print('我是寵物 !')
        
    


dog = Pet("小黑","狗")
cat = Pet("咪咪", "貓")
rat = Pet("阿肥", "米奇")

print(f'{dog.name} : {dog.species}')
print(f'{cat.name} : {cat.species}')
print(f'{rat.name} : {rat.species}')


class RobotPet(Pet):
    def __init__(self, name,species, battery):
        super().__init__("機器"+ name, '機器' + species)
        self.battery = battery
        
    def response(self):
        print('逼逼逼------機油好難喝-------')
        
    def charge(self):
        print(f'{self.name}正在充電，剩餘電量:{self.battery}%')

robot1 = RobotPet('小白','狗',battery = 50)
robot2 = RobotPet('哆啦A夢','貓',battery = 27)
print(f'{robot1.name} : {robot1.species}')
print(f'{robot2.name} : {robot2.species}')

dog.response()
robot1.response()
robot2.charge()


class Animal:
    def __init__(self,name,species):
        self.name = name
        self.species = species
    
    
        
class Rat(Animal):
    def __init__(self,name,species):
        super().__init__(name,species)
        
    def introduce(self):
        print(f'我是{self.species}{self.name}!',end='')
            
    def perform(self):
        print('現在來表演:滾動 !')
class Bird(Animal):
    def __init__(self,name,species):
        super().__init__(name,species)
        
    def introduce(self):
        print(f'我是{self.species}{self.name}!',end='')   
            
    def perform(self):
        print('現在來表演：高空飛行 !')
            
class Fish(Animal):
    def __init__(self,name,species):
        super().__init__(name,species)
        
    def introduce(self):
        print(f'我是{self.species}{self.name}!',end='')
            
    def perform(self):
        print('現在來表演：彈跳~~~ !')
            
def talent_show(animal):
    animal.introduce()
    animal.perform()
        

print('='*30)

mouse = Rat('肥肥','倉鼠')
bird = Bird('哈哈','鸚鵡')
fish = Fish('Zzz','鯉魚王')

talent_show(mouse)
talent_show(bird)
talent_show(fish)


    
