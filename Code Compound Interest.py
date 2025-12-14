#calculate future value using compound interest
#ask user for input values
PV = float(input('Enter the starting principal: '))
R = float(input('Enter the annual interest rate: '))
m = float(input("How many times per year is the interest compounded?: "))
t = float(input('For how many years will the account earn interest?: '))

#convert interest rate from percentage to a decimal
r = R / 100

#calculate future value using compound interest formula 
FV = PV * (1 + r/m)**(m * t)

#output results 
print(f'At the end of 2 years you will have: $ {FV:,.2f}')
