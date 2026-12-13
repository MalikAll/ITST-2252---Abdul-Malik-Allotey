#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 02/01/2026
# FILE:2252_Mallotey_Lesson01_GrpLab.py  2252_ZWojton_Lesson01_IndLab.py / change "Ind" to "Grp" for group labs
# NAME:rest/store
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE: complete lesson group lab

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''

#Global variables

item1 = float(input("what is the cost of item? :\t$"))
item2 = float(input("what is the cost of item? :\t$"))
item3 = float(input("what is the cost of item? :\t$"))

subtotal = item1 + item2+ item3
tax = 0.065
subwTax = subtotal * tax
total = subwTax + subtotal

#print(f"{item1:.2f}")
print(f"Your subtotal is: ${subtotal:.2f}")
print(f"Your tax is: ${subwTax:.2}")
print(f"Your total is: ${total:.2f}")
#main logic
print("Welcome to 2252!\n\n\n\n")




# Leave Console Open
print(input("Hit Enter to Close"))

#Global variables

item1 = float(input("what is the cost of your meal? :\t$"))
tip = float(input("what is your tip? :\t$"))
#item3 = float(input("what is the cost of item? :\t$"))

subtotal = item1
tax = 0.065
subwTax = subtotal * tax
total = subwTax + subtotal + tip

#print(f"{item1:.2f}")
print(f"Your subtotal is: ${subtotal:.2f}")
print(f"Your tax is: ${subwTax:.2}")
print(f"your tip is: ${tip:.2f}")
print(f"Your total is: ${total:.2f}")
#main logic
print("Welcome to 2252!\n\n\n\n")




# Leave Console Open
print(input("Hit Enter to Close"))












    
