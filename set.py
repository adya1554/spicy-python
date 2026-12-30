# set - set is collection of unique items its like distinct no duplicates 

# set is defined by {}
# remove duplicate item when we add repetative value it will remove and keep once
# in set we perform union,union all , intersection, minus
a = {'a','b'}
b = {'c','d','a'}
print(a.union(b))
print(a.difference(b))
print(a.intersection(b))
