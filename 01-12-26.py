'''Check whether a person is eligible to vote
only if they are at least 18 years old and are a citizen.'''

citizen = input("Enter you are citizen(Yes/No: ").capitalize()
age = int(input("Enter your age: "))
if age>=1 and age<=90:
    if age >= 18 and citizen == 'Yes':
        print('You are eligible to vote')
    else:
        print('You are not eligible to vote ')
else:
    print('pls enter a valid age ')