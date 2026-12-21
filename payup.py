print("Welcome to Payup!")

event = input("What was the occasion or event? ")
cost = float(input("How much was it? "))
tip = int(input("Was there a tip or a service charge? Enter a percentage: ").strip("%"))
numOfPeople = int(input("How many people were in your group? "))
serviceCharges = (tip / 100) * cost
total = cost + serviceCharges
individualCost = total / numOfPeople

print(f"Here is the breakdown for {event}:")
print()
print(f"Cost : ${cost:.2f}")
print(f"Service charges : ${serviceCharges:.2f}")
print(f"Group Size : {numOfPeople}")
print(f"Grand Total : ${total:.2f}")
print(f"Each person must payUp: ${individualCost:.2f}")
