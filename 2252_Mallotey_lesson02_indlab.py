#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 02/15/2026  01/08/2026
# FILE:2252_Mallotey_Lesson02_indLab.py  2252_ZWojton_Lesson01_IndLab.py / change "Ind" to "Grp" for group labs
# NAME:Height checker for amuesment park
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE: Asks for input to display output if in range declared in ifs statements

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''


#Global varibales



#main logic
print("Welcome to PRA (Python Rocks Amuesment) park!")
x = float(input("How tall are you in inches?:\t"))
if x <= 29 :
    print("You're in guppy tier your ticket is Free")
if 36 > x >= 30:
    print("You're in Pollywog tier your ticket is $2")
if 42 > x >= 36:
    print("You're in Apprentice tier your ticket is $5")
if 48 > x >= 42:
    print("You're in Explorer tier your ticket is $8")
if x >= 48 :
    print("You're in Adventurer tier your ticket is $10")

# Leave console Open
print(input("Hit Enter to Close"))









    
