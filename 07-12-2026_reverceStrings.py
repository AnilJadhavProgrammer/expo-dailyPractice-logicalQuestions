'''
Reverse a string without using slicing or any other methods.
str1 = 'python'
'''

str1 = 'python'
rev = ''
for char in str1:
    rev = char + rev
print(rev)
