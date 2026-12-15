# lamda function in python 

# addition of two numbers using lambda function

add = lambda x,y: x + y;

print(add(5, 10)) # Output: 15



numbers = [1, 2, 3, 4, 5]

# using lambda function to square each number in the list
squared_numbers = list(map(lambda x: x**2, numbers))
print(squared_numbers) # Output: [1, 4, 9, 16, 25]

# filter even numbers from the list using lambda function
even_numbers = list(filter(lambda x: x % 2 == 0, squared_numbers))
print(even_numbers) # Output: [4, 16]
