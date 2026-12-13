#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 02/15/2026  01/08/2026
# FILE:2252_Mallotey_Lesson03_grpLab.py
# NAME:Brutus distance calculator
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE: take the speed and time to find the distance burtus travelled

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''


#Global varibales

time = int(input("How many hours did brutus play fetch?:"))
speed = int(input("How fast was brutus in miles per hour?:"))
count = 0

for hour in range(1,time + 1):
    count += 1
    distance = speed * count
    print(hour, distance)

#main logic

# Leave console Open
print(input("Hit Enter to Close"))









    
