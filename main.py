# Miguel Reyes 12-28-26
# Coffee Machine

# Drink recipes and starting machine supplies
MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}


def report(resources, money):
    """Print the machine's current resources and money."""
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ${money}")


# Coin values in dollars
penny = 0.01
nickel = 0.05
dime = 0.10
quarter = 0.25


def main():
    machine_on = True
    money = 0

    while machine_on:
        order = input("What would you like? (espresso/latte/cappuccino): ").lower()

        if order == "off":
            machine_on = False
        elif order == "report":
            report(resources, money)
        elif order in MENU:
            drink = MENU[order]

            # Check whether the machine has enough of each ingredient
            enough_resources = True

            for ingredient, amount_needed in drink["ingredients"].items():
                if amount_needed > resources[ingredient]:
                    print(f"Sorry, there is not enough {ingredient}.")
                    enough_resources = False
                    break

            if enough_resources:
                # Convert each coin count into its value in dollars
                pennies = int(input("How many pennies? "))
                pennies = penny * pennies
                nickels = int(input("How many nickels? "))
                nickels = nickel * nickels
                dimes = int(input("How many dimes? "))
                dimes = dime * dimes
                quarters = int(input("How many quarters? "))
                quarters = quarter * quarters

                coins = float(pennies + nickels + dimes + quarters)

                if coins >= drink["cost"]:
                    # Complete the purchase and update the machine's state
                    for ingredient, amount_needed in drink["ingredients"].items():
                        resources[ingredient] -= amount_needed
                    money += drink["cost"]
                    print(f"Here is your {order}, enjoy!")

                    if coins > drink["cost"]:
                        change = coins - drink["cost"]
                        print(f"Here is your change: ${change:.2f}")
                else:
                    print(f"Not enough money, here is your money back: ${coins}")
        else:
            print("Invalid choice, try again.")


main()