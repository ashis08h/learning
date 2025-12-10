a_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
rev_list = a_list[::-1]
print(rev_list)

rev_list2 = list(reversed(a_list))
print(rev_list2)

a_string = "Ashish"
reversed_string = a_string[::-1]
print(reversed_string)

reversed_string2 = "".join(list(reversed(a_string)))
print(reversed_string2)