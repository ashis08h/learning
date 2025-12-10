input_list = [1, 3, 2, 7, 3, 5, 2, 3, 4, 3, 4, 7]
output_list = [3, 3, 3, 3, 7, 7, 4, 4, 3, 3, 5, 1]

temp_dict = {}
unique_list = []

for element in input_list:
    if element not in unique_list:
        unique_list.append(element)
        temp_dict[element] = [element]
    else:
        temp_dict[element].append(element)

print(temp_dict)

sorted_dict = dict(sorted(temp_dict.items(), key=lambda x:x[1], reverse=True))
sorted_list = list(sorted_dict.values())
print(sorted(sorted_list, key=len, reverse=True))