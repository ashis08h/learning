a_list = [1, 2, 8, 7, 0, 1, 0, 0, 9, 9, 8]

# sort a list by builtin method
sorted_list = sorted(a_list)
print(sorted_list)

a_list.sort()
print(a_list)

# sort a list without builtin method

a_list1 = [1, 2, 8, 7, 0, 1, 0, 0, 9, 9, 8]
len_of_a_list = len(a_list1)

for index in range(len_of_a_list):
    for iter in range(len_of_a_list - index - 1):
        if a_list1[iter] > a_list1[iter + 1]:
            a_list1[iter], a_list1[iter + 1] = a_list1[iter + 1], a_list1[iter]
print(a_list1)