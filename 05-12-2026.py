'''
Apply a 20% discount to purchases of at least 5000,
a 10% discount to purchases of at least 2000,
and no discount otherwise;
display the final price.
'''


purchase_amount = input("Enter purchase amount: ")

if purchase_amount.strip() == "":
    print("Error: Purchase amount cannot be empty.")

else:
    try:
        purchase_amount = float(purchase_amount)

        if purchase_amount <= 0:
            print("Error: Amount must be greater than zero.")

        else:
            if purchase_amount >= 5000:
                discount = purchase_amount * 0.20

            elif purchase_amount >= 2000:
                discount = purchase_amount * 0.10

            else:
                discount = 0

            final_price = purchase_amount - discount

            print("Purchase Amount:", purchase_amount)
            print("Discount:", discount)
            print("Final Price:", final_price)

    except ValueError:
        print("Error: Please enter a valid numeric amount.")

