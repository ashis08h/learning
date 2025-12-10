"""
context is an environment where python execute their code. We handle a situation with help of with statement
and the context manager.

context manager is an object which provide two dunder method __enter__ and __exit__ to enter and exit from the context.

when we deal with file based system where we open a file and do some work, and after the work is done if we forget
to close the file then there is a chance of data leak. Here context manager helps us to close the file system.
We can write a custom context manager too.
"""


class CustomContextManager:

    def __enter__(self):
        print("Entering into context.")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exit from context")
        if exc_type:
            print(exc_type)
            print(exc_val)
            print(exc_tb)
            return False
        return True


with CustomContextManager() as manager:
    print("Inside custom context manager")


from contextlib import contextmanager


@contextmanager
def custom_context_manager():
    try:
        print("Before yield just like entering into context")
        yield
        print("After yield just like exiting from context")
    finally:
        print("executing context")


with custom_context_manager():
    print("inside context")


def fun():
    try:
        print("come in 1")
        return 1
    finally:
        return 2


print(fun())
