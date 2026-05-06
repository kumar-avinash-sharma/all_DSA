def remove_dup (arr):
    n = len(arr)
    for i in range(0,n):
        for j in range (i+1,n):
            if arr[i] == arr[j]:
                return arr[i]

    return 

print (remove_dup([1,2,3,4,5,6,7,8,9,11,11,12,13,14,15,16]))
            
