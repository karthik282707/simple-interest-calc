# Simple Interest Calculator

# Input: Get values from the user
principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the annual interest rate (in %): "))
time = float(input("Enter the time (in years): "))

# Calculation: Apply the formula
simple_interest = (principal * rate * time) / 100

# Output: Display the result
print(f"The Simple Interest is: {simple_interest:.2f}")
print(f"Total Amount (Principal + Interest): {principal + simple_interest:.2f}")
