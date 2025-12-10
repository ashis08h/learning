a_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

sq_list = [x**2 for x in a_list]
print("sq_list", sq_list)

even_list = [x for x in a_list if x%2 == 0]
print("even_list", even_list)

b_list = ['ashi', 'as', 'ashish', 'ash', 'a', 'a']

result_dict = {len(x): x for x in b_list}
print("result_dict", result_dict)

sorted_dict = dict(sorted(result_dict.items()))
print("sorted_dict", sorted_dict)

sorted_dict_val = dict(sorted(result_dict.items(), key=lambda x: x[1]))
print(sorted_dict_val)

rev_sorted = dict(sorted(result_dict.items(), reverse=True))
print(rev_sorted)

rev_sorted_by_val = dict(sorted(result_dict.items(), key=lambda x:x[1], reverse=True))
print(rev_sorted_by_val)

l1 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

result_dict = {x:x**2 if x%2 == 0 else x**3 for x in l1}
print(result_dict)
