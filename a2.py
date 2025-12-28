class USA():
    def Capital(self):
        print("WashingtonDc")
    def language(self):
        print("English")

class Nepal():
    def Capital(self):
        print("Kathmandu")
    def language(self):
        print("Nepali")


class India():
    def Capital(self):
        print("Newdelhi")
    def language(self):
        print("hindi")


obj_usa=USA()
obj_nepal=Nepal
()
obj_india=India()
for country in(obj_usa,obj_nepal,obj_india):
    country.capital()
    country.language()
    print("\n")
    
