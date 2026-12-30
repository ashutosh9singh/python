def count_strings_length_divisible_by_3_or_5(strings: list) -> int:
    if(len(strings)==0):
        return 0
    count=0
    for i in strings:
        if(len(i)%3==0 or len(i)%5==0):
            count+=1
    return count
