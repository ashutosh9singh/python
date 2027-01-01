def extra_border_elements(arr: list) -> list:
    result_arr=[]
    if len(arr)<3:
        return arr.copy()
    else:
        return [arr[0], arr[-1]]
