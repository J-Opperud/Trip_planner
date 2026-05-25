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
print("=" * 55)
print("Trip Cost Planner".center (55))
print("=" * 55)

print(f"\nDestination:{destintion_text}\n")
print(F"Distence:{miles_text}\n")



print("-------------------Cost Brakedown-------------------")

print(f"{'Expense':<15}{'Qty.':<15}{'Cost':<15}{'Total':<15}")
print(f"{'Gas':<15}{gallons:<14.2f}${avg_gas_price:<14.2f}${total_gas:<14.2f}")
print(f"{'Hotel':<15}{nights:<14}${avg_hotel_price:<14.2f}${total_hotel}")
print(f"{'Food':<15}{nights:<14}${food:<14.2f}${total_food:<14.2f}")
print("-" * 52)
print(f"{'Trip total':<15}\t\t\t\t    ${Trip_total:<14.2f}")
