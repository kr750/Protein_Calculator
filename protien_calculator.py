print("===== PROTEIN CALCULATOR =====")
weight = float(input("Enter your body weight in kg: "))
print("Here are some activity level")
print("1 for low activity level")
print("2 for light activity level")
print("3 for heavy activity level and muscle building")
activity_level = int(input("\n Select your activity level:"))
if activity_level == 1:
    print("The protein you need per day is ",weight * 0.8,"Grams")
elif activity_level == 2:
    print("The protien you need per day is ",weight * 1.2,"Grams")
elif activity_level == 3:
    print("The protien you need per day is ",weight * 1.8,"Grams")
else:
    print("The input is wrong")

