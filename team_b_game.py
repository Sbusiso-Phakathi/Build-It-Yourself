print("🏪 Welcome to Mama's Spaza! Let's make some money today.")
print("----------------------------------------------------------")
# TODO: Team B, write your code below!

cash_in_till = 50.00
customers_served = 0
stock = ["bread", "maputi", "coke"]


for customers_served in range(1, 6):
    print("Customer number ", customers_served, " walked in.")

    wanted_item = "bread"
    if customers_served <= 3:
       # wanted_item = input("Which Item do you want? ")
        print("Wanted item ", wanted_item)
    else:
        print("Wanted item sweets")
      
    Available_stock = input("Is item in stock?")
    if Available_stock in stock:
        print("In stock")
        
    else:
        print("Out of stock")
        print("Sorry, we don't have that")
      
    if Available_stock == Available_stock in stock:
        cash_in_till += 15.00 
        print("Cash in the till is", cash_in_till)
        if cash_in_till > 100:
                    print("💰 We are making greate profit!")
        customers_served +1
        print("Customers served", customers_served)
        print("-----------------------------------")

if cash_in_till > 100:
     print("Huge success")
elif cash_in_till > 50:
     print("Not bad")
elif cash_in_till <= 50:
     print("Eish, we lost money!")
else:
     if cash_in_till == 0:
      print("We might have to shut this Shop down!")


       
    

   



