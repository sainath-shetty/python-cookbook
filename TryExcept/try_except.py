# try except block is used to handle the exceptions in python, it is used to catch the exceptions and handle them gracefully without crashing the program

try:
    f= open('TryExcept/sample.txt','r')
except Exception:
    print("Oops someting went wrong")

# display the particular error message which occured
try:
    f= open('TryExcept/sample.txt','r')
except Exception as e:
    print(f"Oops someting went wrong Error is {e}")

# catch FileNotFoundError directly
try: 
    f= open('TryExcept/sample.txt','r')
except FileNotFoundError as e:
    print(f"Error: {e}")

# other exception which fails with name error 
# try: 
#     var=sainath
#     f= open('TryExcept/sample.txt','r')
# except FileNotFoundError as e:
#     print(f"Error: {e}")

# catch multiple exception

try: 
    # var=sainath
    f= open('TryExcept/sample.txt','r')
except (FileNotFoundError,NameError) as e:
    print(f"Error: {e}")
else:
    print("File opened successfully")
    contents= f.read()
    f.close()
    print(contents)
finally:
    print("This will always execute")
    # these block is used if we are working on any database connection or any network connection, we can use this block to close the connection, so that it will not be left open in case of any error occurs in the try block

# raise Exception

try: 
    # var=sainath
    f= open('TryExcept/corrupt_file.txt','r')
    if f.name=='TryExcept/corrupt_file.txt':
        raise Exception("This file is corrupted")

except (FileNotFoundError,NameError) as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Error: {e}")
else:
    print("File opened successfully")
    contents= f.read()
  
    print(contents)
finally:
    f.close()
    print("This will always execute")
    # these block is used if we are working on any database connection or any network connection, we can use this block to close the connection, so that it will not be left open in case of any error occurs in the try block

