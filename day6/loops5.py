# Write a Python program to create a simple 
# ATM withdrawal system.
# - Set the initial account balance to ₹10,000.
# - Ask the user to enter the withdrawal amount.
# - If the withdrawal amount is less than or equal to the balance, process
#  the withdrawal.
# - If the amount is greater than the balance, 
# display "Insufficient Balance".
# - Do not allow the user to withdraw a negative amount.
# - Display the remaining balance after a successful transaction.

initial = 10000
while(initial>0):
    print("welcome to ATM \n")
    
    amount = int(input("Enter the amount to withdraw: "))
    if (amount<=initial): #(amount>0 and amount<=initial):
        initial = initial - amount

    else:
        print("Insufficient Balance")
    print("the remaining balance is: ", initial, "\n \n")