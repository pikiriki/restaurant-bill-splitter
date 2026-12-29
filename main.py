pasta = float(input("Enter pasta price: "))
lemonade = float(input("Enter lemonade price: "))

total = pasta + lemonade

people = int(input("Enter number of people: "))

if people <= 0:
    print("Number of people must be positive.")
else:
    share = total / people

    print(f"Total bill: ₹{total:.2f}")
    print(f"Each person pays: ₹{share:.2f}")