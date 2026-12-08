# Conditional Statement

print('Grade Checker')
print('-------------')

marks = (int(input('Enter your Marks: ')))


if marks >= 90:
    grade = 'A'
    
elif marks >= 75:
    grade = 'B'
    
elif marks >=60:
    grade = 'C'
    
else:
    grade = 'Fail'
    
print('Your Marks: ', marks)
print('Your Grade: ', grade)