"""
Program: taxform.py
Author: Aaran Moody

Compute a person's income tax. Input will be the user's gross income and number of dependents. Output is the income tax owed.
"""
 
 # Initialize the constants
 TAX_RATE = 0.20
 STANDARD_DEDUCTION = 10000.0
 DEPENDENT_DEDUCTION = 3000.0

 # Request the inputs
 grossincome = float(input("Enter the gross income: "))
 numdependents = int(input("Enter the number of dependents: "))

 # Compute the income tax
 taxableincome = grossincome - STANDARD_DEDUCTION - (DEPENDENT_DEDUCTION * numdependents)
 incometax = taxableincome * TAX_RATE

 # Display the income tax amount
 print("Your income tax amount is $" + str(incometax))

 # Final input to prevent window closure
 input("Press ENTER to exit")