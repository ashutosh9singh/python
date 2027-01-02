def transfer_amount(accounts, sender, recipient, amount):
    if sender in accounts and recipient in accounts and amount>=0 and accounts[sender]>=amount:
        accounts[sender]-=amount
        accounts[recipient]+=amount
