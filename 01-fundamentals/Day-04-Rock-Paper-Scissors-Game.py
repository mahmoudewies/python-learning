#=================================================================
# PROJECT: Rock Paper Scissors Game
# CATEGORY: Python Fundamentals
#=================================================================
# LEARNING FOCUS:
# [01] Lists & Nested Lists
# [02] Random Module       -> random.randint()
# [03] List Indexing
# [04] ASCII Art
#=================================================================

import random
import sys
ROCK = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

PAPER = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

SCISSORS = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
print("="*45)
print("         Welcome In Rock Paper Scissors Game")
print("="*45)
print("     THE RULES OF THE GAME ")
print("="*45)
print("To Choose (ROCK)->".ljust(30)+"Press 0")
print("To Choose (Paper)->".ljust(30)+"Press 1")
print("To Choose (Scissors)->".ljust(30)+"Press 2")
#=================================================================
# LISTS Section
the_inputs=[0,1,2]
win_list=[[0,2],[1,0],[2,1]]
lose_list=[[0,1],[1,2],[2,0]]
#=================================================================
# THE Input Section 
ur_choice= int (input("TO BEGIN THE GAME PLEASE CHOOSE : "))
comp_choice= random.randint(0,2)
#=================================================================
#Game Structure
if ur_choice not in the_inputs:
    print("INVALID INPUT!!!!!!")
    sys.exit()
else :
    print ("YOUR CHOICE : \n")
    if ur_choice == 0 :
        print(ROCK)
    elif ur_choice == 1:
        print(PAPER)
    elif ur_choice== 2:
        print(SCISSORS)
    print ("THE COMPUTER CHOICE : \n")
    if comp_choice == 0 :
        print(ROCK)
    elif comp_choice == 1:
        print(PAPER)
    elif comp_choice== 2:
        print(SCISSORS)
    if ur_choice == comp_choice :
        print("="*45)
        print (" ".ljust(20)+"Draw :):)")
        print("="*45)
    elif [ur_choice,comp_choice] in win_list :
        print("="*45)
        print (" ".ljust(15)+"You Win @@")
        print("="*45)
    elif [ur_choice , comp_choice] in lose_list :
        print("="*45)
        print (" ".ljust(15)+"You lose :(:(")
        print("="*45)
