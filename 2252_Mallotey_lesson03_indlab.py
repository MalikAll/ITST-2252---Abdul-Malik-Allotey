#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 03/05/2026  01/08/2026
# FILE:2252_Mallotey_Lesson03_indLab.py
# NAME:Brutus chess game
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE:ask for an input and either creates a chess board to play or defualts to non answer

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''


#Global varibales
play = input("would you like to play chess?{Y/N}?:")
var1 = "abcdefgh"
if play == "Y":
    for char in var1:
        for numb in range(8,0,-1):
            print(char + str(numb),end = " ")
        print()
else:
    print("Awww see you next time!")
#main logic

# Leave console Open
print(input("Hit Enter to Close"))









    
