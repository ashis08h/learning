from copy import copy, deepcopy


original_list = [1, 2, 3, [1, 2, 3], 9]

# example of shallow copy
copied_list = original_list.copy()

copied_list[3][1] = 99

print('copied_list', copied_list)
print('original_list', original_list)


# example of deepcopy
original_list1 = [1, 2, 3, [1, 2, 3], 9]
copied_list1 = deepcopy(original_list1)

copied_list1[3][1] = 88
print('copied_list1', copied_list1)
print('original_list1', original_list1)