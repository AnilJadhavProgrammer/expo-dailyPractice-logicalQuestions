'''Decide whether a day is suitable for outdoor activity
when the temperature is between 18 and 30 degrees inclusive
and it is not raining.'''


try:
    temperature = int(input("Enter temperature: "))

    raining = input("Is it raining? (y/n): ").lower().strip()

    if raining not in ("y", "n"):
        print("Please enter only 'y' or 'n'.")

    elif 18 <= temperature <= 30 and raining == "n":
        print("Day is suitable for outdoor activity")

    else:
        print("Day is not suitable for outdoor activity")

except ValueError:
    print("Invalid input! Please enter a valid integer for temperature.")
