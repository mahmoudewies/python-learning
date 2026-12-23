# ============================================================
# Project: Tip Calculator
# CATEGORY: Python Fundamentals
# ============================================================
#
# LEARNING FOCUS:
# - Data Types
# - Variables
# - Type Conversion
# - Mathematical Operators
# - Arithmetic Expressions
# - Built-in Functions (round)
# ============================================================
# Example Usage:
# Total Bill: $100
# Tip Percentage: 10%
# Number of People: 2
# Each Person Pays: $55.00
# ============================================================
# Collecting data from the user
print("=" * 45)
print("           TIP CALCULATOR")
print("=" * 45)

total_bill = float(input("  What was the total bill? $"))
print("-" * 45)

tip = int(input("  How much tip would you like to give? (10, 12, 15): "))
print("-" * 45)

people_number = int(input("  How many people to split the bill? "))
print("=" * 45)
# ============================================================
# Calculating the tip
tip_amount = (total_bill * tip) / 100
total_with_tip = total_bill + tip_amount
each_person = round(total_with_tip / people_number, 2)
# ============================================================
# The Bill Formatting
print("             BILL SUMMARY")
print("-" * 45)
print(f"  Total Bill       : ${total_bill:.2f}")
print(f"  Tip Percentage   : {tip}%")
print(f"  Tip Amount       : ${tip_amount:.2f}")
print(f"  Total With Tip   : ${total_with_tip:.2f}")
print("-" * 45)
print(f"  Number of People : {people_number}")
print(f"  Each Person Pays : ${each_person:.2f}")
print("=" * 45)
print("       Thank you for using Tip Calculator!")
print("=" * 45)
