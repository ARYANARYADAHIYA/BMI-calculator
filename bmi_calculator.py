"""BMI Calculator"""

def bmi(w,h):
    return w/(h*h)

def cat(v):
    if v<18.5:return "Underweight"
    if v<25:return "Normal weight"
    if v<30:return "Overweight"
    return "Obese"

print("=== BMI Calculator ===")
try:
    w=float(input("Weight (kg): "))
    h=float(input("Height (m): "))
    b=bmi(w,h)
    print(f"\nBMI: {b:.2f}")
    print("Category:",cat(b))
except ValueError:
    print("Invalid input.")
