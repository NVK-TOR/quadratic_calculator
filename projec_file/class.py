
#constructor
class Dog:
    def __init__(self, x, y):  #constructor
        self.x = x
        self.y = y
    def bark(self):
        print(f'{self.x} loves Barking, woof woof!!😂😂') #self.x x variable can be random based on differnt users so 
        
#inheritance
class Mammal:
    def walk(self):
        print("i love walking")
    
class Dog(Mammal):
    pass


class Cat(Mammal):
    pass
#3hr:04