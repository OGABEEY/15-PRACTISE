balance = 20000
pay = 3400
trip = 0
spend = 0

trips = ["home-university", "university-bazaar", "bazaar-gym", "gym-home"]

for t in trips:
    if balance >= pay:
        balance = balance - pay
        trip += 1
        spend = spend + pay
        print(f"{t} -{pay}, balance: {balance}")
    else:
        print("Not enough money!")
        break

print(f"End of day. Trips: {trip}, spent: {spend} so'm")
