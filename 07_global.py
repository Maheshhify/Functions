def sum(a,b):
    print("hey i am mahii")
    c = a+b
    global z # please modify  global z
    z = 7  # this will refer to global variable z and not create a lacal variable z
    return c

z = 9
print(sum(4,6))
print(z)

# IPM NOTE 
# This allows functions to change global variables, 
# but excessive use of global is discouraged as it can make debugging harder