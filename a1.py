from abc import ABC,abstractmethod

class class1(ABC):
    def print(self,x):
        print("Value:",x)
    @abstractmethod
    def task (self):
     print("We are inside of abstract method ")
        

class  testclass(class1):
   def task(self):
      print("We are inside of testclass task")

obj=testclass()
obj.task()
obj.print(100)