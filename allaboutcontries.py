#class 1
class India():
    def capital(self):
        print("Now Delhi is the capital of India")

    def language(self):
        print("Hindi is the language most widely known across India")

    def type(self):
        print("India is a developing country")

#class 2
class USA():
    def capital(self):
        print("Washington, D.C. is the capital of USA")

    def language(self):
        print("English is the primary language of USA")

    def type(self):
        print("USA is a developed country")

#object creation
obj_ind = India()
obj_Usa = USA()

for country in (obj_ind, obj_Usa):
    country.capital()
    country.language()
    country.type()