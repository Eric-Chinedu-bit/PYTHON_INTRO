'''
A local variable can be converted into a global variable using a global keyword (Using "global x ")
'''

name = 'obi'

def greet():
    global name 
    name = 'ada'
    return name

greet()
print(name)
