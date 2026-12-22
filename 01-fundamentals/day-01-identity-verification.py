# ============================================================
# PROJECT: Identity Verification System
# CATEGORY: Python Fundamentals
# ============================================================
#
# DESCRIPTION:
# A simple program that collects the user's name and gender,
# then generates a personalized identity profile.
#
# CONCEPTS & TOOLS USED:
#
# [01] Variables & Data Types
# [02] User Input          -> input()
# [03] Output              -> print()
# [04] String Concatenation
# [05] F-Strings           -> Formatted Output
# [06] Comments            -> Code Documentation
#***********************************************************
# EXAMPLE USAGE:
#
# Input:
# Gender: Mr
# First Name: Mahmoud
# Last Name: Ewis
#
# Output:
# Hello Mr Mahmoud Ewis.
# Identity profile created successfully.
#
#************************************************************
#you can make a comment by click (cntrl+/)
print("="*45)
print("**Welcome to our Identity Verification System **")
print("="*45)
# ============================================================
# Store the user's personal information in variables.
gender=input("Please Enter your Gender(Mr/Ms) : \n")
first_name=input("Please Enter your first name: \n")
last_name=input("Please Enter your last name : \n")
# =============================================================
print("="*45)
print("             IDENTITY PROFILE")
print("="*45)
# ============================================================
# Use an f-string to insert variables directly into the output.
print (f"Hello {gender} {first_name} {last_name} ." )
print("\nIdentity profile created successfully.")
# ============================================================
print("=" * 45)
print("             END OF SESSION")
print("=" * 45)
