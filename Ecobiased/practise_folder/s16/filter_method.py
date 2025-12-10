def is_even(num):
    return num % 2 == 0


def is_even_1(num):
    if num % 2 == 0:
        return True
    else:
        return False


numbers = [0, 1, 2, 3, 4, 5, 6]

even_numbers = filter(is_even, numbers)
print("even_numbers", list(even_numbers))

even_numbers1 = filter(is_even_1, numbers)
print("even_numbers1", list(even_numbers1))
