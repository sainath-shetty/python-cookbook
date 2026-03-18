def decorator_function(original_function):
    def wrapper_function(*args, **kwargs):
        print("Wrapper executed this before {}".format(original_function.__name__))
        return original_function(*args,**kwargs)
    return wrapper_function

def addition(a,b):
    return a+b
# one way 
result = decorator_function(addition)
print(result(8,8));
# another way
print(decorator_function(addition)(5,3))
