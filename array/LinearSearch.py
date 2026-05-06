def linear(arr ,n ):
  
    j=0
    new_arr=[]

    for i in range(len(arr)):
        if arr[i] == n :
            new_arr.append(i)
            j+=1
    return new_arr

print(linear([1,2,3,4,5,6,8,6,4,12,6] , 6))