print("------------LOAN SYSTEM-------------")
LoanAmount = float(input("Enter the loaned amount:"))
Annual_rate = float(input("Enter the rate: "))
Year = float(input("Enter the years: "))
print("-----------------------------------")

Interest = (LoanAmount * Annual_rate * Year)/100
Total_repayment = LoanAmount + Interest
print("-----------------------------------")
print("--------TOTAL LOAN PAYMENT---------")
print(f"Loan A mount: {LoanAmount}")
print(f"Annual rate: {Annual_rate}")
print(f"Loan period: {Year} years" )
print(f"Interest: {Interest}" )
print(f"Total repayment: {Total_repayment}" )
print("-----------------------------------")
