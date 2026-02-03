total_bill = float(input("enter the total bill amount: "))
people = int(input("enter the number of people: "))

share_per_person = total_bill / people
print(f"total bill: {total_bill}. each person pays: {share_per_person}")
print(type(total_bill))
print(type(people))
print(type(share_per_person))
