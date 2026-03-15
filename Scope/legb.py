'''
LEGB
Local , Enclosing, Global , Built-in these are the 4 scopes in python
'''

import builtins
print(dir(builtins))
# x= 'global x'   global scope

m= min([1,2,3,4,5]) # builtin scope
print(m)
def test():
    global x  # turning x to global scope 
    x='local x'
    print(x)

def test2(z):
    print(z)



test()
print(x)

test2('local z')

def outer():                       # enclosing scope 
    a= 'enclosing a'
    def inner():
        nonlocal a   # to access the variable a in the outer function we need to declare it as nonlocal
        a= 'local a'
        print(a)
    inner()
    print(a)

outer()