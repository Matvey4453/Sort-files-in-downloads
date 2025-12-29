class Person:
    def __init__(self,name,age=12,color = 'white'):
        print("hello new object is",self,name,age,color)
        self.name = name 
        self.age = age 
        self.color = color 

Jessa = Person('Jessa')

print(Jessa)
        

        
    
