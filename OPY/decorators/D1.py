# closures

def outer_function(func):
    message = "Hello"

    def inner_function(*args, **kwargs):
        print(message)
        print(func(*args, **kwargs))
    return inner_function

'''print("Calling outer_function with 'Hello'")
my_func = outer_function(len)
print("Calling the returned inner_function")
my_func()  # This will print "Hello"
'''

## Decorator

@outer_function
def introduction(msg):
    return f"{msg}"

introduction("Hi from my side")