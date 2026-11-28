def pay_bill(balance: int, bill: int) -> int:
    # balance is the current account balance
    # bill is the amount to be paid
    if balance >= bill:
        return balance - bill
    
    return balance

# do not modify below this line
print(pay_bill(100, 50))
print(pay_bill(100, 100))
print(pay_bill(100, 150))
