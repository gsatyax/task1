# fn to find the square of a number
def square(n):
    return n**2


# fn to find the avg of three number
def avg(a, b, c):
    return(a + b + c) / 3


# calling the square fn
num = float(input('Enter a number '))
print('The Square of', num, 'is', square(num))

print()

# calling the Average fn
n1 = float(input('Enter the First Number '))
n2 = float(input('Enter the Second Number '))
n3 = float(input('Enter the Third Number '))

print('The Average of the three number is', avg(n1, n2, n3))