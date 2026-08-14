# -*- coding: utf-8 -*-
"""
Created on Fri Jul 24 13:28:39 2026

@author: user
"""

class Creature():
    count = 0
    def __init__(self,name,power):
        self.name = name
        self.power = power
        
    def attack(self):
        pass
    
    @classmethod
    def increment_count(cls):
        cls.count += 1
    
    @classmethod
    def get_count(cls):
        return cls.count
    
    @staticmethod
    def warning():
        print('攻擊會消耗魔力，小心使用！')
    
    
class Dragon(Creature):
    def attack(self):
        if self.power < 30:
            raise TooWeakException(self.name, self.power)
        print(f'{self.name}使出物理攻擊，傷害是{self.power}')
        Creature.increment_count()
        
class Phoenix(Creature):
    def attack(self):
        if self.power < 30:
            raise TooWeakException(self.name, self.power)
        print(f'{self.name}使出魔法攻擊，傷害是{self.power}')
        Creature.increment_count()

        
class Trainer():
    def __init__(self,name):
        self.name = name
        self.pets = []
        
    def add_creature(self,creature: Creature):
        self.pets.append(creature)
        print(f'訓練師{self.name}收服了{creature.name}')
        
    def train_all(self):
        print(f'訓練師{self.name}指揮寵物攻擊')
        print('='*30)
        Creature.warning()
        
        for idx,pet in enumerate(self.pets, 1):
            print(f'\n進度{idx}/{len(self.pets)} 輪到{pet.name}準備攻擊')
            try:
                pet.attack()
                print('='*30)
            except TooWeakException as e:
                print(e)
                    
class TooWeakException(Exception):
    def __init__(self,name, power):
        super().__init__(f'警告:{name}的力量值只有{power}，太虛弱了無法發動攻擊')
        
        
if __name__ == "__main__":
    j = Trainer('John')
    
    d = Dragon("暴龍",100)
    p = Phoenix("佛克使",50)
    b = Dragon("鯉魚王",0)
    
    j.add_creature(d)
    j.add_creature(p)
    j.add_creature(b)
    
    j.train_all()
   
    
    
    
    
    
    