def to_lower(func):
    def wrapper():
        result = func()
        return result.lower()
    return wrapper


@to_lower
def hello_text():
    return "Hello Text"


print(hello_text())


def add_symbol1(func):
    def wrapper():
        result = func()
        return result + "!"
    return wrapper


def add_symbol2(func):
    def wrapper():
        result = func()
        return result + "&"
    return wrapper


@add_symbol1
@add_symbol2
def say_hello():
    return "Say Hello"


print(say_hello())


def greet(func):
    def wrapper(*args, **kwargs):
        print("Good morning")
        func(*args, **kwargs)
        print("Thank you")
    return wrapper


@greet
def add_number(a, b):
    print(a + b)


add_number(5, 6)


def add_extra(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result + 10
    return wrapper


@add_extra
def subtract_number(a,b):
    return a -b


print(subtract_number(5, 2))


def tag_print(tag):
    def decorator(func):
        def wrapper(*args, **kwargs):
            print(f"{tag} calling function {func.__name__}")
            return func(*args, **kwargs)
        return wrapper
    return decorator


@tag_print("DEBUG")
def greet1(name):
    print(f"Hello {name}")


greet1("Ashish")


def fun1(func):
    def wrapper():
        print(1)
        result = func()
        print(1.1)
        return result + '1'
    return wrapper


def fun2(func):
    def wrapper():
        print(2)
        result = func()
        print(2.2)
        return result + '2'
    return wrapper


@fun2
@fun1
def fun():
    return "xyz"


print(fun())

# the print statement before fun() statement will print in the same order as decorator assigned.
# the print statement after fun() statement will print in the fifo order means first input first output order
# opposite to the first case
# the return statement will also work as fifo order. same as second order.
