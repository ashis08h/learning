def generate_seq(input_list):
    for num in input_list:
        yield num


seq = generate_seq([1, 2, 3, 4, 5])
print(seq.__next__())
print(seq.__next__())
print(seq.__next__())
print(seq.__next__())
print(seq.__next__())
# print(seq.__next__()) raise StopIteration error.


def generate_fibonacci(n):
    a, b = 0, 1
    for index in range(n):
        yield a
        a,b = b, a+b


seq = generate_fibonacci(20)

print(seq.__next__())
print(seq.__next__())
print(seq.__next__())
print(seq.__next__())
print(seq.__next__())
print(seq.__next__())
print(seq.__next__())
