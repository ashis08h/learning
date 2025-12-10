class Person:

    company_name = "Rudra coresoft technologies pvt ltd"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"My name is {self.name}, my age is {self.age} and company name is {self.company_name}")

    @classmethod
    def change_company(cls, new_company):
        cls.company_name = new_company


p = Person("Ashish", 30)
p.info()

p.change_company("Accenture")
p.info()
