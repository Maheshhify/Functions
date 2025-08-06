def sum(a,b):
    # a & b are lacal variables bcz they are inside the function
    c = a+b
    z = 1 # it creates a lacal variable called z  which is destroyed after this function returns 
    return c

def greet():
    z = 55 # lacal variable
    print("hello")

z = 8  # z is global variable
print(sum(8,6))
print(z)