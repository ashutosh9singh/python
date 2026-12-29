def compute_electricity_bill(units: int) -> float:
    cost=0
    if(units<=200):
        cost=0.5*units
    elif(units<=400):
        cost=150+(0.75*units)
    elif(units>400):
        cost=300+(0.90*units)
    return cost
