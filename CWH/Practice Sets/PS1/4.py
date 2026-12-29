'''
4. Write a python program to print the contents of a directory using the os module. Search online for the function which does that.
'''
import os

# specify the directory
directory_path = "C:\\Users\\freedom\\Desktop\\D\\Python-Fundamentals\\CWH\\"

# list all files and directories in the specificed path
contents = os.listdir(directory_path)

# print each file and directory name
for item in contents:
    print(item)