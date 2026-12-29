def is_arithmetic_progression(sequence: list) -> bool:
    diffrence=sequence[1]-sequence[0]
    is_sequence=1
    for i in range(1,len(sequence)):
        if diffrence==sequence[i]-sequence[i-1]:
            continue
        else:
            is_sequence=0
            break
    if (is_sequence):
        return True
    else:
        return False
