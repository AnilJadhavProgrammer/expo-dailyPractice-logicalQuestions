'''
Python Program to Find the Sum of Digits of a Number
Using a while loop.
'''

num = int(input("Enter a number: "))

if num < 0:
    num = abs(num)

total = 0

while num > 0:
    digit = num % 10
    total = total + digit
    num = num // 10

print("Sum of digits:", total)