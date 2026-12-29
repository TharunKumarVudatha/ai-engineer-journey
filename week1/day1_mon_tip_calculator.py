print("=== Tip Calculator ===")
bill = float(input("How much was the bill? "))
tip_percent = float(input("What tip percent do you want to give(e.g. 10, 15, 20,)? "))
people = int(input("How many people are splitting the bill? "))

tip_amount = bill*(tip_percent/100)
total = bill+tip_amount
per_person = total/people

print()
print(f"Bill: {bill:.2f}")
print(f"Tip({tip_percent}%): {tip_amount:.2f}")
print(f"Total: {total:.2f}")
print(f"Each person pays:{per_person:.2f}")