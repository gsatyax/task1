# Calculator using Operators

print('------Simple Calculator-----')

# taking two numbers from the user
num1 = float(input('Enter the First Number '))
num2 = float(input('Enter the Second Number '))

# taking the operator from the user
print('Enter 1 for Addition')
print('Enter 2 for Substraction')
print('Enter 3 for Multiplication')
print('Enter 4 for Division')
print('Enter 5 for Modulus')

operator = int(input('Enter the Number to perform your required calculation '))

if operator == 1:
    print('The Sum of the Entered Numbers is:', num1 + num2)
    
elif operator == 2:
    print('The Difference of the Entered Numbers is:', num1 - num2)
    
elif operator == 3:
    print('The Product of the Entered Numbers is:', num1 * num2)
    
elif operator == 4 and num2 == 0:
    print('Error...... Cannot Divide by Zero...!')
    
elif operator == 4:
    print('The Quotient of the Entered Numbers is:', num1 / num2)
    
elif operator == 5 and num2 == 0:
    print('Error...... Cannot Divide by zero')

elif operator == 5:
    print('The Modulus of the Entered Numbers is:', num1 % num2)
else:
    print('Please Choose a valid Number')