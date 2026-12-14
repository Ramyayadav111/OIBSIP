print("===========BMI CALCUATOR==========")
try:
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in meters: "))
    if weight<=0 or height<=0:
        print("ERROR: Weight and height must be positive numbers.")
    else:
        bmi = weight / (height * height)
        print("\nYour BMI is:", round(bmi,2))
        if bmi < 18.5:
            print("Category: Underweight")
        elif bmi < 25:
            print("Category: Normal")
        elif bmi < 30:
            print("Category: Overweight")
        else:
            print("Category: Obese")
except ValueError:
    print("ERROR: Please enter valid numbers only.")
print("\n Thank you for using BMI Calculator!")

