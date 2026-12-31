#=================================================================
# PROJECT: Caesar Cipher
# CATEGORY: Python Fundamentals
#=================================================================
# LEARNING FOCUS:
# [01] Lists & List Operations
# [02] Functions & Parameters
# [03] For Loops           -> Iteration
# [04] Conditional Logic   -> if / else
# [05] String Operations   -> index(), lower()
# [06] Mathematical Logic  -> Modulo (%)
#=================================================================
logo = """           
 ,adPPYba, ,adPPYYba,  ,adPPYba, ,adPPYba, ,adPPYYba, 8b,dPPYba,  
a8"     "" ""     `Y8 a8P_____88 I8[    "" ""     `Y8 88P'   "Y8  
8b         ,adPPPPP88 8PP"""""""  `"Y8ba,  ,adPPPPP88 88          
"8a,   ,aa 88,    ,88 "8b,   ,aa aa    ]8I 88,    ,88 88          
 `"Ybbd8"' `"8bbdP"Y8  `"Ybbd8"' `"YbbdP"' `"8bbdP"Y8 88   
            88             88                                 
           ""             88                                 
                          88                                 
 ,adPPYba, 88 8b,dPPYba,  88,dPPYba,   ,adPPYba, 8b,dPPYba,  
a8"     "" 88 88P'    "8a 88P'    "8a a8P_____88 88P'   "Y8  
8b         88 88       d8 88       88 8PP""""""" 88          
"8a,   ,aa 88 88b,   ,a8" 88       88 "8b,   ,aa 88          
 `"Ybbd8"' 88 88`YbbdP"'  88       88  `"Ybbd8"' 88          
              88                                             
              88           
"""
print(logo)
print("="*65)
print ("               Welcome To Caesar Cipher Project")
print("="*65)

#======================================================================================
#Data
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l',
            'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
#======================================================================================
#Functions:-
def caesar (orginal_text ,shift_amount,encode_or_decode):
    caesar_text=""
    if encode_or_decode == "decode":
        shift_amount *=-1
    for t in orginal_text:
        if t not in alphabet :
            caesar_text+=t
        else:
            shift_position= alphabet.index(t)+shift_amount
            shift_position %= len(alphabet)
            caesar_text += alphabet[shift_position]
    print(f"Here is the {encode_or_decode}d result: {caesar_text}")
#======================================================================================
#Varibles:-
should_Continue = "yes"
#======================================================================================
#Main Structure
while should_Continue == "yes":
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))
    caesar(orginal_text=text,shift_amount=shift,encode_or_decode=direction)
    should_Continue = input(
        "Type 'yes' if you want to go again. Otherwise, type 'no':\n"
    ).lower()
print("="*65)
print(" "*25+"Goodbye!")
print("="*65)

