#!/usr/bin/env python  #What is this line for? Watch the SHEBANG video in lesson 01

# DATE: 02/15/2026  01/08/2026
# FILE:2252_Mallotey_Lesson07_indLab.py  2252_ZWojton_Lesson01_IndLab.py / change "Ind" to "Grp" for group labs
# NAME:Short name of script, exp: drams and gills converion
# AUTHOR(s): Zack Wojton, Malik Allotey
# PURPOSE: Accept user input to convert measurements between gills and drams

'''
use this template for all scripts
update the header, lines 1-8, every script
Rename the file as stated in line 4
'''

#Global variables

#main logic
def main():
    winners = []
    start_year = 1903

    try: #caution for opening files in case they break or an error appears
        with open("WorldSeriesWinners.txt", "r") as file:
            for line in file:
                winners.append(line.strip())
    except FileNotFoundError:
        print("File not found. Make sure it's in the correct directory.")
        return

    while True:
        team = input("Enter a team name (or 'No Winner'), or 'q' to quit: ").lower()

        if team == 'q':
            print("Goodbye.")
            break

        count = 0
        years = []


        for i in range(len(winners)):
            if winners[i].lower() == team:
                count += 1
                years.append(start_year + i)

        
        if count > 0:
            print(f"{team.title()} won {count} times.")
            print("Years:", years)
        else:
            print("That team did not win any World Series (or invalid input).")


main()
# Leave Console Open
print(input("Hit Enter to Close"))













    
