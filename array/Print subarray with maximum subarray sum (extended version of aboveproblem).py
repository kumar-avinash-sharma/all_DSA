# find max subarray (continuous array ) with max sum 
# BRUTE FORCE is to use three loops
# better use 2 loops 

# def max_subarray(arr):
#     max_sum=float('-inf')
#     n=len(arr)
#     for i in range (n):
#         new_sum=0
#         for j in range(i,n):
            
#             new_sum+=arr[j]

#             if new_sum > max_sum:
#                 max_sum =new_sum
#     return max_sum



# BEST WAY KADANE'S ALGORITHM 

def max_subarray(arr):
    




print(max_subarray([-2,-3,4,-1,-2,1,5,-3]))

