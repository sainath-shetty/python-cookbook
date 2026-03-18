import time
import logging

logging.basicConfig(level=logging.INFO) # these was done just becuse i was not able to see the logs in the terminal

def logger(original_function):
    def wrapper_function(*args, **kwargs):
        logging.info("Wrapper executed this before {}".format(original_function.__name__))
        return original_function(*args,**kwargs)
    return wrapper_function

def timer(func):
    def wrapper(*args,**kwargs):
        t1=time.time()
        result=func(*args,**kwargs)
        t2=time.time()
        print("time taken to execute {} is {}".format(func.__name__,t2-t1))
        return result
    return wrapper

@timer   # decorator
def add_numbers(a,b,c):
    time.sleep(3)
    return a+b+c

print(add_numbers(5,6,7))

# using multiple decorators at once 

@logger
@timer
def multiply_numbers(a,b):
    time.sleep(2)
    return a*b

print(multiply_numbers(5,6))