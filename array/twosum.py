# BRUTE-FORCE IS USE TWO LOOPS TWO POINTRS
# BETTER USE HASHMAP   cant underrstand 

# two pointer 

def sum(arr , target):
    
    i=0
    n=len(arr)
    j=n-1
    result=[]
    while i<j :
        sum=arr[i]+arr[j]
        if sum <target:
            i+=1
        elif sum>target:
            j=j-1
        elif sum==target:
            i+=1
            result.append([arr[i],arr[j]])
    return result




print(sum([2,5,6,8,11],8))