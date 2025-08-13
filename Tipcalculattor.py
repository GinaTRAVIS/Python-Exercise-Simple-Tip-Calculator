bill= float(input("Enter Total bill amount"))
tip_percentage= float(input("Enter the tip percentage "))

number_of_people= int(input("How many people will split the bill"))

Tip_amount= bill * (tip_percentage /100)

Total_amount=bill + Tip_amount

Amount_per_person=Total_amount / number_of_people

print(f"Tip_amount = {Tip_amount}")

print(f"Total_amount = {Total_amount}")

print(f"Amount_per_person ={Amount_per_person}")
