#=================================================================
# PROJECT: Password Generator
# CATEGORY: Python Fundamentals
#=================================================================
# LEARNING FOCUS:
# [01] Lists & List Operations
# [02] For Loops           -> range()
# [03] Random Module       -> random.choice()
# [04] List Methods        -> append()
# [05] Randomization       -> random.shuffle()
#=================================================================
letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i',
    'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r',
    's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I',
    'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R',
    'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]

numbers = [
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9'
]

symbols = [
    '!', '@', '#', '$', '%', '^', '&', '*', '(', ')',
    '-', '_', '=', '+', '[', ']', '{', '}', '\\', '|',
    ';', ':', "'", '"', ',', '.', '<', '>', '/', '?',
    '`', '~'
]
print("="*60)
print("         Welcome To Password Generator Program :) ")
print("="*60)
#=======================================================================
#Input Section
n_letters=int(input("How Many Letters Would You Like In Your Password ? : "))
n_symbols=int(input("How Many Symbols Would You Like In Your Password ? : "))
n_numbers=int(input("How Many NUmbers Would You Like In Your Password ? : "))
#=======================================================================
#Variables
password=""
password_list=[]
#=======================================================================
#Libraries
import random
#=======================================================================
#Program Structure
for let in range (0,n_letters):
    password_list.append(random.choice(letters))
for sym in range (0,n_symbols):
    password_list.append(random.choice(symbols))
for num in range (0 ,n_numbers):
    password_list.append(random.choice(numbers))
#=======================================================================
#make the data random to make the password harder to crack
random.shuffle(password_list)
#=======================================================================
#The Final Password
for char in password_list:
    password+=char
print("*"*60)
print(f"        Your Password Is : {password}")
print("*"*60)
