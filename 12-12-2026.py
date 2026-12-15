'''
Write a Python program to compress a given string by replacing each distinct character with the character followed by its total number of occurrences. Maintain the order of the characters based on their first appearance in the string.
Input:
s = "aaabbcccc"

Expected Output:
a3b2c4
'''

s = input("Enter a string: ")

if s == "":
    print("Please enter a valid string")

else:
    result = ""

    for i in s:
        if i not in result:
            count = s.count(i)
            result = result + i + str(count)

    print("Compressed String:", result)