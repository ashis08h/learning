a_list = [1, 2, 3]
print(dir(a_list))
print(help(a_list))


class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age


p = Person("Ashish", 30)
print(p.name)
print(p.age)

print(p.__dir__())
print(p.__dict__)