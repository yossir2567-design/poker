def check_int(arr:list):
    flag = True
    for i in arr:
        try:
            n = int(i)
            if n < 1 or n > 5:
                flag = False
                break
        except ValueError:
            flag = False
            break
    return flag