# Dictionaries in Python 

# Dictionary: a collection of key-value pairs
# Example of Dictionary
d = {'name': 'John', 'age': 25}
print(d)
print(d['name'])
dict1 = {}
print(type(dict1))
# d.add('name', 'Hardik')
# d.add('age', '25')

d["name"] = "Hardik"
print(d)

print(d.get("age"))
print(d.keys())
print(d.values())
print(d.items())