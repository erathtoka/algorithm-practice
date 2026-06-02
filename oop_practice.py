#定义Animal类:
class Animal:
    def __init__(self,name,age):
        self.name = name
        self.age=age

    def speak(self):
        print(f"{self.name} is making a sound")

    def info(self):
        print(f"Name:{self.name},Age:{self.age}")

#定义Dog类（继承Animal）
class Dog(Animal):
    def __init__(self,name,age,breed):
        super().__init__(name,age)
        self.breed = breed
    
    def speak(self):
        print(f"{self.name} says:Woof!Woof!")

    def info(self):
        super().info()
        print(f"Breed:{self.breed}")

#定义Cat类（继承Animal）
class Cat(Animal):
    def __init__(self,name,age,color):
        super().__init__(name,age)
        self.color = color
    
    def speak(self):
        print(f"{self.name} says: Meow! Meow!")

    def info(self):
        super().info()
        print(f"Color:{self.color}")

#测试代码
if __name__ == "__main__":

    #创建Dog对象
    dog = Dog("Buddy",5,"Golden Retriever")
    dog.speak()
    dog.info()

    print("\n" + "="*30 + "\n")

    #创建Cat对象
    cat = Cat("Whiskers",3,"Orange")
    cat.speak() 
    cat.info()