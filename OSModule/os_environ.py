import os 

print(os.environ.get('USERPROFILE'))
# file_path = os.getcwd() + "/test.txt"
file_path = os.path.join(os.getcwd(), "test2.txt")
print(file_path)

print(os.path.basename(file_path))
print(os.path.dirname(file_path))
print(os.path.split(file_path))
print(os.path.exists(file_path))
print(os.path.isdir(file_path))
print(os.path.isdir(os.getcwd()))
print(os.path.isfile(file_path))
print(os.path.splitext(file_path))   # splits the file name and extension and returns a tuple (file_name, extension)
print(dir(os.getcwd()))