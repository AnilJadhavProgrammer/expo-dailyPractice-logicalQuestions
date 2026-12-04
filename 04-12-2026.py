'''Calculate parking charges at 30 per hour for the first 2 hours,
 20 per hour for the next 3 hours,
 and 10 per hour after that;
 round partial hours up and reject nonpositive durations.'''
try:
    hours = float(input("Enter parking hours: "))

    if hours <= 0:
        print("Please enter a positive duration")

    else:
        if hours % 1 != 0:
            hours = int(hours) + 1

        else:
            hours = int(hours)

        if hours <= 2:
            charges = hours * 30

        elif hours <= 5:
            charges = 60 + (hours - 2) * 20

        else:
            charges = 120 + (hours - 5) * 10

        print("Total parking charges:", charges)

except ValueError:
    print("Please enter a valid number")
