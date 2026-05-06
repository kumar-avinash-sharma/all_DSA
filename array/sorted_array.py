def is_sorted(arr):
    n = len(arr)
    if n<=1:
        return True 

    decreasing = False
    increasing = False

    for i in range(1,n) :
        if arr[i-1] >arr[i]:
            decreasing = True

        else:
            increasing = True

    return decreasing , increasing 


print(is_sorted([9,8,7,6]))
