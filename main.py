age= int(input("enter your age"))
gender= input("enter your gender")
if age >=18:
    if gender == "male":
      print ("ELIGIBLE")
    else:
      print("NOT ELIGIBLE")
else:
    print("NOT ELIGIBLE")
