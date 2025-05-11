# Exception Handling in Python
try:
    a = int(input("Enter a Number\n"))
    b = int(input("Enter a Number\n"))
    print(a/b)
except Exception as e:
    print("Please enter a valid number ", e)