# Trip details, there are some elements that I would also add if I was a more advanced programmer a yes/no for dirving straight through, a input on how many hours they would drive/day. which would affect the overall hotel and food costs in a real world scenario.
destintion_text = input("\n Enter Destination:")
miles_text = input("\n Enter miles to destination:")
distence_mi = float(miles_text)
vehicle_mpg = input("Vehicle's estmated m.p.g:")
Mpg = float(vehicle_mpg)
num_nights = input("How many night are you staying?")
nights = int(num_nights)
food_cost = input("Estimation on food expenditures?")
food = float(food_cost)
avg_gas_price = float(4.51)
avg_hotel_price = float(175.00)

# Formulas 

gallons = distence_mi / Mpg
total_gas = gallons * avg_gas_price
total_hotel = nights * avg_hotel_price
total_food = (nights + 1) * food

subtotal = gallons + total_gas + total_hotel + total_food
Trip_total = subtotal


# header
print("=" * 40)
print("Trip Cost Planner".center (40))
print("=" * 40)

print(f"\nDestination:{destintion_text}\n")
print(F"Distence:{miles_text}\n")



print("--------------Cost Brakedown------------")


print(f"Gas\t{gallons:.2f}gal @ ${avg_gas_price:.2f}/gal:\t ${total_gas:.2f}")
print(f"Hotel\t {nights} nights @ ${avg_hotel_price:.2f}:\t ${total_hotel}")
print(f"Food\t {nights} days @ ${food:.2f}:\t ${total_food:.2f}")
print("-" * 40)
print(f"{'Trip total':<15}\t\t\t ${Trip_total:.2f}")