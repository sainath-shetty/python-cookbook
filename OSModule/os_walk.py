import os

curr_dir=os.getcwd()
# os.walk() generates the file names in a directory tree by walking the tree either top-down or bottom-up. For each directory in the tree rooted at the directory top (including top itself), it yields a 3-tuple (dirpath, dirnames, filenames).
print(list(os.walk(curr_dir))) 
for dirpath, dirnames, filenames in os.walk(curr_dir):
    print(f"Directory path: {dirpath}")
    print(f"Directory names: {dirnames}")
    print(f"File names: {filenames}")
    print()
