# ============================================================
# PROJECT: Python Pizza Billing System
# CATEGORY: Python Fundamentals
# ============================================================
#
# CONCEPTS & TOOLS USED:
#
# [01] Variables & Data Types
# [02] User Input          -> input()
# [03] Output              -> print()
# [04] Conditional Logic   -> if / elif / else
# [05] Comparison Operators
# [06] String Methods      -> .upper() / .ljust()
# [07] F-Strings           -> Formatted Output
# [08] String Concatenation
# [09] String Formatting   -> Receipt Alignment
# [10] Basic Input Validation
#
# ============================================================
print("="*45)
print("     Welcome to python pizza delveries!")
print("="*45)
bill=0
receipt=""
size=input("What Size Do You Want ? ( S , M , L ) : ").upper()
if size == "S":
    bill=10
elif size == "M":
    bill=15
elif size == "L":
    bill=20
else:
    print("="*45)
    print("!!!!INVALID CHOICE !!!!")
    print("="*45)
if size in ["S","M","L"]:
    receipt+=f"Pizza size ({size})".ljust(30) + f"{bill:.2f} $ \n"
#===============================================================================
#pepperoni section

    pepperoni=input("Do you want pepperoni? (Y/N): ").upper()
    if pepperoni =="Y" :
        bill+=5
        receipt+=f"Pepperoni ".ljust(30)+ "$5.00\n"

    elif pepperoni != "N" :
        print("="*45)
        print("!!!!INVALID CHOICE !!!!")
        print("="*45)
#===============================================================================
#extra cheese section
    extra_cheese=input("Do you want extra cheese? (Y/N): ").upper()
    if extra_cheese =="Y" :
        bill+=2
        receipt+=f"Extra Cheese ".ljust(30) + "$5.00\n"
    elif extra_cheese !="N":
        print("="*45)
        print("!!!!INVALID CHOICE !!!!")
        print("="*45)
#===============================================================================
#Receipt section
    print("-"*45)
    print(f"             Your Final Receipt")
    print("-"*45)
    print(receipt+"-"*45+"\n"+"TOTAL".ljust(30) + f"${bill:.2f}")
    print("-"*45)
