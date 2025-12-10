ips = [1, 2, 3, 3, 4, 5, 6, 1, 2, 1, 2, 3, 4, 5, 6]

longest_list = []
count_list = []
temp_list = []
count = 0

for index in range(len(ips)):
    if index == 0:
        temp_list.append(ips[index])
        count += 1
    elif ips[index] - ips[index - 1] == 1:
        temp_list.append(ips[index])
        count += 1
        if index == len(ips) - 1:
            longest_list.append(temp_list)
            count_list.append(count)
    else:
        longest_list.append(temp_list)
        temp_list = [ips[index]]
        count_list.append(count)
        count = 1

max_continue_length_count = max(count_list)
max_continue_length_index_count = count_list.index(max_continue_length_count)
print(longest_list[max_continue_length_index_count])
# print(max_continue_length_index_count)
# print(max_continue_length_count)
#
# print(longest_list)
# print(temp_list)