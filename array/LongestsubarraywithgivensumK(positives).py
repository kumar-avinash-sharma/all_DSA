# to find contiguous sub array in the real array with sum =k 
# can use brute force 

# SLIDING WINDOW
def find(arr,k):
    sum = 0 
    i=0
    result=[]
    for j in range(len(arr)):
        sum+=arr[j]

        if sum==k :
            result.append([i,j])
            i+=1

        if sum>k:
            # also have to remove the value of i from sum
            sum=sum-arr[i] 
            i+=1

    return result


print(find([1,2,1,1,1,3,2],3))