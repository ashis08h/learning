# example with error
try:
    x = 10/0
    print("this won't run")
except ZeroDivisionError:
    print("you can not divide by zero")
else:
    print("This run when not exception")
finally:
    print("This will always run")

# example with no error
try:
    x = 10/2
    print("This will run")
except ZeroDivisionError:
    print("You can not divide by zero")
else:
    print("This run when no exception")
finally:
    print("This will always run")

# example with multiple except
try:
    #num = int('23')
    num = int('abc')
except ZeroDivisionError:
    print("You can not divide by zero")
except ValueError:
    print("Invalid conversion to int")
else:
    print("This run when no exception")
finally:
    print("cleanup: closing resource")
