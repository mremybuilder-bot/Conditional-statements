sales=int(input("Please enter the sale price of an item."))
cost=int(input("Please enter the cost price of an item."))
if sales>cost:
    profit=sales-cost
    print("You have made a profit.")
    print(f"You have got a profit of {profit}")
elif sales==cost:
    print("You have nor lost or gained money")
else:
    print("you have lost money.")
    lost=cost-sales
    print(f"You have a loss of {lost}")