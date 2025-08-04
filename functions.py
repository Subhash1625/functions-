## functions in python
def addition(a, b):
    result = (a + b)
    return result
x = addition(100, 200)
print(x)

def substraction(a, b):
    result = (a - b)
    return result
x = substraction(200, 100)
print(x)

def multiplication(a, b):
    result = (a * b)
    return result
x = multiplication(2, 5)
print(x)


def addition(a, b):
    result = (a + b)
    return result
res = addition(2, 5)
print(res)

def multiplication(c, d):
    result = (c * d)
    return result
res = multiplication(5, 5)
print(res)

## In the functions are using result (res) another one is x  (x) these are used in the functions in python.

## varible length keyword arguments

def addition(a,** kwargs):
    #print(kwargs)
    s = 0
    for key, value in kwargs.items():
        s+=value
    return s
res = addition(30,c=20,d=30)
print(res)
