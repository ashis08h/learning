# example of set
set1 = {1, 2, 3, 4}
print("set1", set1)
print(type(set1))

set1.add(5)
print(set1)

set1.remove(4)
print(set1)

# example of frozenset

frznset = frozenset({1, 2, 3, 4})
print(frznset)
print(type(frznset))

set2 = {4, 5, 6, 7}

common = set1 & set2
print(common)

union = set1 | set2
print(union)

common1 = set1.intersection(set2)
print(common1)

union1 = set1.union(set2)
print(union1)