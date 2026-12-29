'''
CHAPTER 1 : Modules, Comments & Pip

Module : A file containing code that is written by someone else(usually), which can be imported and used in our programs.
Two types of Modules:
- Built-in Modules which are preinstalled with Python
- External Modules which need to be installed using pip

PIP : Is the package manager for Python, we can use pip to install external modules on our 

Comments : Used to write something which the programmer does not want to execute like explaning the code, notes, etc.
Types of Comments:
- Single Line Comments :  #This is a single line comment
- Multiline Comments: 
"""
this
is
a
multiline
comment
"""
'''

try:
    import pyjokes
    jokes = pyjokes.get_joke()
    print(jokes)
except ModuleNotFoundError:
    print("Pyjokes not found")
finally:
    print("\nThe End\n")