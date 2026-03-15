import os
from datetime import datetime

# print(dir(os))
print(os.getcwd())

os.chdir("C:/Users/ShettySainat/Desktop")
print(os.getcwd())
os.chdir("C:/Users/ShettySainat/Desktop/MasterPython")
print(os.listdir())

# os.mkdir("TestFolder")
# os.rename("TestFolder1", "TestFolder2")
# os.mkdir("TestFolder1/subFolder") # FileNotFoundError: [WinError 2] The system cannot find the file specified: 'TestFolder1/subFolder'
# os.makedirs("TestFolder1/subFolder") # recursively creates directories

# fd = os.open("test.txt", os.O_CREAT)
# os.close(fd)  # creates an empty file
print(os.listdir())
print(os.stat("test.txt"))
mode_time = os.stat("test.txt").st_mtime
print(datetime.fromtimestamp(mode_time))
