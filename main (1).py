qualification = input("Enter yes is have degree else no:")
experience = int(input("Enter your experience:"))
if qualification == "yes":
    if experience >=2:
        print("Primary level job")
    else:
        print("Secondary level job")
else:
   print("Not eligible")