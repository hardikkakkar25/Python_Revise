s = {3,5,6,7,5}
print(s)
print(type(s))
s1 = {3,4,5,6,7}



print(s1.pop())
print(s1.intersection(s))
print(s1.union(s))

s2 = set()
print(type(s2))


# create a set from a list
l = [1,2,3,3,4,4,5,6]
lset = set(l)

print(lset)
# First in first out 
lset.add(7)
lset.pop()
print(lset)