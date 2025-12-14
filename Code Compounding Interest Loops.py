#code compound interest with loops 
def get_valid_input(str_prompt, b_allow_zero=False):
    while True:
        try:
            flt_value = float(input(str_prompt))
            if flt_value < 0 or (not b_allow_zero and flt_value == 0):
                print("value must be positive" + (" or zero." if b_allow_zero else "."))
            else:
                return flt_value
        except ValueError:
            print("Input must be positive numeric value")

#ask user for inputs
flt_deposit = get_valid_input("What is the Original Depost (positive value): $")
flt_interestRatePct = get_valid_input("What is the Interest Rate (positive value): ")
int_months = int(get_valid_input("Enter number of months: "))
flt_goal = get_valid_input("What is the Goal Amount (can enter 0 but not negative): $", b_allow_zero=True)

#convert interest rate to decimal
flt_monthlyRate = (flt_interestRatePct / 100) / 12


flt_balance = flt_deposit
for int_month in range(1, int_months + 1):
    flt_interest = flt_balance * flt_monthlyRate
    flt_balance += flt_interest
    print(f"{int_month}\t${flt_balance:,.2f}")

#predict months to reach goal
flt_predictedBalance = flt_deposit
int_goalMonths = 0

while flt_predictedBalance < flt_goal:
    flt_predictedBalance += flt_predictedBalance * flt_monthlyRate
    int_goalMonths += 1

#output
print(f"\n It will take: {int_goalMonths:,} months to reach your goal of ${flt_goal:,.2f}.")
