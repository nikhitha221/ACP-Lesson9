age = int(input("Enter your age: "))
if age >= 10:
    age2 = input("Are you under the age of 20?(yes/no) ")
    if age2.lower() == "yes":
        print("You can join the class")
    else:
        print("You can't join the class")
else:
    print("You can't join the class")