#"""
#Project/File Name: CS 111: Module 1 Demo
#Author:           Adam Bysarovich
#Date Created:     september 8, 2025
#Last Modified:    september 8, 2025

#Purpose:          [this code is for demonstrating how functions work in python]

#Dependencies:     [n/a]
#Usage:            [run the main.py file]
#Inputs:           [Describe expected input if any]
#Outputs:          [Describe output, if any]
#Notes:            [n/a]
#"""

#without functions - two customer totals from a store

# with functions - makes it clean and reusable
#"""

#without functions - two customer totals from a store
print("welcome to the store!")
print("=" *20)
user1_total = 25.99 +15.50+0.75
user1_tax = user1_total + 0.07
user1_final = user1_total + user1_tax
print(f'user 1 total: {user1_final: .2f}')

print("welcome to the store!")
print("="*20)
user2_total = 30.99 + 15.00+45.69
user2_tax = user2_total + 0.07
user2_final = user2_total + user2_tax
print(f'user 2 total: {user2_final: .2f}')

print("welcome to the store!")
print("="*20)
user3_total = 66.55+79.62+35.99
user3_tax = user3_total + 0.07
user3_final = user3_total + user3_tax
print(f'user 3 total: {user3_final: .2f}')