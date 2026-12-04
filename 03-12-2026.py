'''Separate even and odd numbers into two different lists.'''
even = []
odd = []

try:
    numbers = int(input("Enter a number: "))

    if numbers < 0:
        print("Please enter a positive integer")

    else:
        for num in range(1, numbers + 1):
            if num % 2 == 0:
                even.append(num)
            else:
                odd.append(num)

        print(f"The even numbers list is {even}")
        print(f"The odd numbers list is {odd}")

except ValueError:
    print("Please enter a valid integer")
