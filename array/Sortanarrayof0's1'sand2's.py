# BRUTE FORCE use .sort but TC=O(n logn)
# BETTER SOLUTION   USE three count and count number of 0 1 and 2 and create a new array by appending them 

# def a(arr):
#     count0=count1=count2=0

#     for i in range(len(arr)):
#         if arr[i] ==0:
#             count0+=1
#         elif arr[i]==1:
#             count1+=1
#         elif arr[i]==2:
#             count2+=1

#     for i in range(count0):
#         arr[i]=0

#     for i in range(count0+1,count1):
#         arr[i]=1

#     for i in range(count1+1,count2):
#         arr[i]=2

#     return arr






# BEST SOLUTION IS THREE POINTER  dutch national flag algorithm 
# USE THREE POINTER 
# CHECK NOTES
def a(arr):
    print("started")
    low=0
    mid=0
    n=len(arr)

    high=n-1
    while mid<=high:
        
        if arr[mid]==0:
            
            arr[low],arr[mid]=arr[mid],arr[low]
            
            mid+=1
            low+=1

        elif arr[mid]==1:
            mid+=1

        elif arr[mid]==2:
            arr[high],arr[mid]=arr[mid],arr[high]
            
            high-=1

    return arr

print(a([0,1,2,2,0,1,1]))
