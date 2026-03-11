def get_balance(bal):
    print(f'\nYour balance is ${bal:.2f}')

def handle_deposit(bal):
    deposit = input("\nHow Much Would You Like to Deposit?:\n\n")
    try: 
        deposit = float(deposit)
    except:
        print("\nInvalid entry")
        return bal
    
    if deposit < 0:
        print("\nInvalid dollar amount")
        return bal
    bal = deposit + bal
    print(f'\nYou have deposited ${deposit:.2f}. Your new balance is ${bal:.2f}')
    return bal

def handle_withdrawal(bal):
    withdrawal = input("\n How Much Would You like to withdraw?:\n\n")
    try:
        withdrawal = float(withdrawal)
    except:
        print("Invalid entry")
        return bal
    
    try:
        withdrawal = abs(float(withdrawal))
    except ValueError:
        print("Invalid withdrawal amount")
        return bal
    
    if withdrawal > bal:
        print("Not enough money in your account")
        return bal
    bal = bal - withdrawal
    print(f'\nPlease take your ${withdrawal:.2f}. Your balance is now ${bal:.2f}')
    return bal

balance = 500
while True:

    client = str(input("\nPlease select from the following menu options:\n\n (B)alance\n (D)eposit\n (W)ithdraw\n (Q)uit?\n\n").upper())
        
    if client == 'B':
        get_balance(balance)

    elif client == 'D':
        balance = handle_deposit(balance)
    
    elif client == 'W':
        balance = handle_withdrawal(balance)

    elif client == 'Q':
        print("\nHave a nice day!\n")
        break
