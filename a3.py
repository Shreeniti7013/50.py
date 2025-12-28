#cats and dog
class Cat:
    def __init__(self,name):
        self.name=name
    def make_sound(self):
        print("I am a cat.My name is",self.name)
        print("Meow meow")

class dog:
    def __init__(self,name):
        self.name=name
    def make_sound(self):
        print("I am a dog.My name is",self.name)
        print("Bark")

cat1=Cat("kitty")
dog1=dog("doggy")

for animal in (cat1,dog1):
    animal.make_sound()