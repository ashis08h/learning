def longest_non_repetive_substring(input_string):

    temp_list = []
    count_list = []
    count = 0
    result_list = []

    for char in input_string:
        if char not in temp_list:
            temp_list.append(char)
            count += 1
        else:
            result_list.append(temp_list)
            count_list.append(count)
            count = 1
            temp_list = [char]
    max_count_ement = max(count_list)
    max_count_index = count_list.index(max_count_ement)
    result_list_max = result_list[max_count_index]
    return "".join(result_list_max)

print(longest_non_repetive_substring("abcdeabcdefbb"))
print(longest_non_repetive_substring("abc adef ghij jkl"))