'''Separate even and odd numbers into two different lists.'''
try:
    numbers = int(input("Enter a number: "))
    if numbers < 0:
        print("Please enter a positive integer")
    else:

        even = []
        odd = []
        for num in range(1,numbers):
            if num % 2 == 0:
                even.append(num)
            else:
                odd.append(num)
        else:
            print(f'The even numbers list is {even}')
            print(f'The odd numbers list is {odd}')
except ValueError:
    print("Please enter valid integer")
