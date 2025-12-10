# example of single inheritence


class Person:

    def __init__(self, name):
        self.name = name

    def show(self):
        print(f"I am {self.name}")


class Employee(Person):

    def get_salary(self, new_salary):
        print(f"My new salary is {new_salary}")


e = Employee('Ashish')
print(e.name)
e.get_salary(2300)


class Employee1:

    def __init__(self):
        print("I am from employee1")


class Employee2:
    def __init__(self):
        print("I am from employee2")


class MainEmployee(Employee2, Employee1):
    pass


main_emp = MainEmployee()


class A:
    # def show(self):
    #     print("I am from class A.")
    pass


class B:
    def show(self):
        print("I am from class B.")
    pass


class C:
    # def show(self):
    #     print("I am from class C.")
    pass


class P:
    def show(self):
        print("I am from class P.")


class D(A, C):
    # def show(self):
    #     print("I am from class D.")
    pass


class E(B, C):
    def show(self):
        print("I am from class E.")


# class MainClass(B, C):
#     pass


# mc = MainClass()
# mc.show()
#
#
# class MainClass1(C, B):
#     pass
#
#
# mc1 = MainClass1()
# mc1.show()


# class MainClass2(B, D):
#     pass
#
#
# mc2 = MainClass2()
# mc2.show()


# class MainClass3(D, B):
#     pass
#
#
# mc3 = MainClass3()
# mc3.show()


class F(D, C):
    # def show(self):
    #     print("I am from class F.")
    pass


class P:
    def show(self):
        print("I am from class P.")


class MainClass4(F, P):
    pass


mc4 = MainClass4()
mc4.show()

