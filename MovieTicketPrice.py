age = int(input("Enter age: "))

if age < 18:
    print("Ticket Price: Rs.150")
elif age >= 18 and age < 60:
    print("Ticket Price: Rs.250")
else:
    print("Ticket Price: Rs.200")