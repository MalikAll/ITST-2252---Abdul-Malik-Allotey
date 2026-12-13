#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 02/15/2026  01/08/2026
# FILE:2252_Mallotey_Lesson02_grpLab.py  2252_ZWojton_Lesson01_IndLab.py / change "Ind" to "Grp" for group labs
# NAME:Short name of script, exp: drams and gills converion/color mixer
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE: Accept user input to convert measurements between gills and drams/Takes inputs to create other outputs dependent on if statements

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''

#Global variables




#main logic
print("Dram and gill conversion for cider")

ounces = float(input("how many ounces of cider would you like?:\t"))

drams = ounces * 8
gills = ounces / 4

if drams > 1024:
               print("That is a lot maybe purchase a gallon?")
elif drams < 100:
    print("This is a small amount, maybe get a pint?")
else:
    print("this went wrong, error")
# Leave Console Open
print(input("Hit Enter to Close"))

#Global varibales



#main logic
print("Color mixer 10000 ver 1.0")
print("please pick one of the options, RED, BLUE, or YELLOW")
c1 = input("What color?:\t").lower()
c2 = input("What is your other color?:\t").lower()

if (c1 == "red" and c2 == "blue") or (c1 == "blue" and c2 == "red") :
    print("that's purple")
if (c1 == "yellow" and c2 == "blue") or (c1 == "blue" and c2 == "yellow") :
    print("that's green")
if (c1 == "red" and c2 == "yellow") or (c1 == "yellow" and c2 == "red") :
    print("that's orange")
# Leave console Open
print(input("Hit Enter to Close"))









    
