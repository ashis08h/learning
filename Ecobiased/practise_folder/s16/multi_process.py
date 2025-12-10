# import multiprocessing
#
#
# def square_number(num):
#     return num**2
#
#
# if __name__ == '__main__':
#     numbers = [1, 2, 3, 4, 5]
#
#     with multiprocessing.Pool(processes=3) as pool:
#         result = pool.map(square_number, numbers, chunksize=1) # here chunksize is optional
#     print("result", result)


import multiprocessing


def square_number(num):
    return num ** 2


if __name__=='__main__':
    numbers = [1, 2, 3, 4, 5]
    with multiprocessing.Pool(processes=3) as pool:
        result = pool.map(square_number, numbers, chunksize=3) # here chunksize is optional
        print(result)
