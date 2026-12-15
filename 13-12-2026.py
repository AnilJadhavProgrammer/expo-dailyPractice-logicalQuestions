'''
Given a list of integers,
move all zeros to the end of the list without changing the
relative order of the non-zero elements.
'''

numbers = [0, 1, 0, 3, 12]

result = []

for i in numbers:
    if i != 0:
        result.append(i)

for i in numbers:
    if i == 0:
        result.append(i)

print(result)