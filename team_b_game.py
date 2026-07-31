print("🏪 Welcome to Mama's Spaza! Let's make some money today.")
# TODO: Team B, write your code below!

cash_in_till = 50.00
customer_served = 0
stock = ["bread", "maputi", "coke"]


for customer_served in range(1, 6):
    print("Customer number ", customer_served, " walked in.")

    wanted_item = "bread"
    if customer_served <= 3:
       # wanted_item = input("Which Item do you want? ")
        print("Wanted item ", wanted_item)
    else:
        print("Wanted item sweets")
      
    Available_stock = input("Is item in stock?")
    if Available_stock in stock:
        print("In stock")
    else:
        print("Out of stock")

    if Available_stock == Available_stock in stock:
        cash_in_till += 15.00 #not finalized continue tmr
        print("Cash in the till is", cash_in_till)

    

   



