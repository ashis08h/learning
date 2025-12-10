class MyClass:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @staticmethod
    def add_number(num1, num2):
        return num1 + num2


mc = MyClass("Ashish", 29)
print(mc.add_number(2, 3))
print(MyClass.add_number(5, 6))

# Both the statement will work either we can access add_number method with object or with class name.