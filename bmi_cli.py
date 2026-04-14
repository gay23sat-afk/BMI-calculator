def calculate_bmi(weight, height):
    return weight / (height ** 2)

def get_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 24.9:
        return "Normal weight"
    elif bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

try:
    weight = float(input("Enter weight (kg): "))
    height = float(input("Enter height (meters): "))

    if weight <= 0 or height <= 0:
        print("Invalid input! Values must be positive.")
    else:
        bmi = calculate_bmi(weight, height)
        category = get_category(bmi)

        print(f"\nYour BMI is: {bmi:.2f}")
        print(f"Category: {category}")

except ValueError:
    print("Please enter valid numeric values!")