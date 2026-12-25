menu = {
    "espresso":{
        "water":50,
        "coffee":18,
       "milk":0,
        "price":150
    },
    "cappuccino":{
        "water":100,
        "coffee":18,
       "milk":100,
        "price":300
    },
    "latte":{
        "water":200,
        "coffee":24,
       "milk":150,
        "price":250
    }
}

resources = {
    "water":300,
   "milk":200,
    "coffee":100,
    "total_money":0
}

accepted_coins = {
    "quarter":25,
    "dime":10,
    "nickel":5,
    "penny":1
}


def display_resources():
    for key,val in resources.items():
        dollar_amount = f"{val/100:.2f}"
        if key in ("water","milk"):
             print(f"{key}: {val}ml")
        if key == "coffee":
            print(f"{key}: {val}g")
        if key == "total_money":
            print(f"{key}: ${dollar_amount}")


def check_drink(drink):
    return drink in menu


def check_resources_key(key):
    return key in ("water","coffee","milk")


def check_available_drink(drink):
    if not check_drink(drink):
        return False

    for key,val in resources.items():
        if not check_resources_key(key):
            continue

        if resources[key] < menu[drink][key]:
            return False

    return True


def make_payment(drink):
    while True:
        try:
            quarters = int(input("How many quater ?"))
            dimes = int(input("How many dimes ?"))
            pennies = int(input("How many pennies ?"))
            nickels = int(input("How many nickel ?"))
            if quarters < 0 or dimes < 0 or  pennies < 0 or nickels < 0:
                print("Enter the number of coins (e.g. 0, 1, 2, 3...). Do not enter fractions or negative numbers.")
                continue

        except ValueError:
            print("invalid input ❌. Enter the number of coins (e.g. 0, 1, 2, 3...). Do not enter fractions or negative numbers.")
            continue
        break

    total_payment = 0
    change = 0

    for coin,val in accepted_coins.items():
        if coin == "quarter":
            total_payment += val * quarters
        if coin == "dime":
            total_payment += val * dimes
        if coin == "penny":
            total_payment += val * pennies
        if coin == "nickel":
            total_payment += val * nickels

    menu_price =  menu[drink]["price"]

    if total_payment < menu_price:
        return False

    change = (total_payment - menu_price)/100
    
    print("Transaction was successful ✅ ")
    print(f"change: {change:.2f}")

    resources["total_money"]+=menu_price
    return True


def deduct_available_drink(drink):
    for key,val in resources.items():
        if not check_resources_key(key):
            continue
        resources[key]-= menu[drink][key]


def coffee_machine():
    while True:
        prompt = input("What would you like? (espresso/latte/cappuccino):").lower().strip()
        if prompt == "report":
            display_resources()

        elif prompt == "off":
            return "terminate"

        elif check_drink(prompt):
            if check_available_drink(prompt):
                confirm_payment = make_payment(prompt)

                if confirm_payment:
                    deduct_available_drink(prompt)
                    print(f"your drink is ready to be served.")

                else:
                    print(f"Insufficient payment. Please try again.")

            else:
                print("The order drink is currently not available.")

        else:
            print("Invalid input ❌.")


def restart_game():
    while True:
        result = coffee_machine()
        if result == "terminate":
            return 
        while True:
            question = input("will your like to order a coffee ? (y/n).").lower().strip()
            if question == "y":
                break
            elif question == "n":
                return
            else:
                print("invalid input enter either (y/n).")

restart_game()


    



