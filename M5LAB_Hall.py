
# Decie Hall
# Date
# P5LAB
# A self checkout machine that calculates change for a customer

import random

# Function to determine change returned to customer
def disperse_change(change):

    if change == 0:
        print("No change due")
        return

    # Calculate dollars
    num_dollars = change // 100
    change = change - (num_dollars * 100)

    # Calculate quarters
    num_quarters = change // 25
    change = change - (num_quarters * 25)

    # Calculate dimes
    num_dimes = change // 10
    change = change - (num_dimes * 10)

    # Calculate nickels
    num_nickels = change // 5
    change = change - (num_nickels * 5)

    # Calculate pennies
    num_pennies = change // 1

    # Display dollars
    if num_dollars > 0:
        print(num_dollars, end=" ")
        if num_dollars == 1:
            print("Dollar")
        else:
            print("Dollars")

    # Display quarters
    if num_quarters > 0:
        print(num_quarters, end=" ")
        if num_quarters == 1:
            print("Quarter")
        else:
            print("Quarters")

    # Display dimes
    if num_dimes > 0:
        print(num_dimes, end=" ")
        if num_dimes == 1:
            print("Dime")
        else:
            print("Dimes")

    # Display nickels
    if num_nickels > 0:
        print(num_nickels, end=" ")
        if num_nickels == 1:
            print("Nickel")
        else:
            print("Nickels")

    # Display pennies
    if num_pennies > 0:
        print(num_pennies, end=" ")
        if num_pennies == 1:
            print("Penny")
        else:
            print("Pennies")


# Create the main function
def main():
    print("Welcome to the Self-checkout")

    # Generate a random amount between 0.01 and 100.00
    amount_due = random.uniform(0.01, 100.00)
    print(f"You owe ${amount_due:.2f}")

    # Ask customer how much cash they will put in
    cash = float(input("How much cash will you put in the self-checkout? "))

    # Calculate change in cents
    change = round((cash - amount_due) * 100)

    # Display change
    if change < 0:
        print("You did not enter enough money.")
    else:
        print("Change Due:")
        disperse_change(change)


# Call the main function
if __name__ == "__main__":
    main()
