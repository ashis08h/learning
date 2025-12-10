# example of fibonacii series without recursion

def fibonacii_series(input_num):
    series = []
    a, b = 0, 1

    for index in range(input_num):
        series.append(a)
        a, b = b, a+b
    return series


print(fibonacii_series(10))


# example of fibonacii series with recursion

def generate_fibonacii_series(input_num):

    if input_num <= 1:
        return input_num
    else:
        return generate_fibonacii_series(input_num-1) + generate_fibonacii_series(input_num-2)


for i in range(10):
    print(generate_fibonacii_series(i), end=" ")

