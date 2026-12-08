file = open('intro.txt', 'w')
file.write('Hello, My name is Satya Prakash Singh.\n')
file.write('I am pursuing B.Tech in AI and Data Science.\n')
file.write('I am curently doing an Intership at Internova')
file.close()

print('File Created Successfully')
print()

file = open('intro.txt', 'r')
content = file.read()
file.close()

print('File Contents: ')
print(content)