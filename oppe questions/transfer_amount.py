#Transfer amount
def transfer_amount(accounts:dict, sender:str, recipient:str, amount:int):
    for i in accounts:
        if sender in accounts and recipient in accounts and amount>=0 and accounts[sender]>=amount:
            accounts[sender]-=amount
            accounts[recipient]+=amount
