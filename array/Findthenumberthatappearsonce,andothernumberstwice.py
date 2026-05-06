# BRUTE-FORCE
# def find_single(arr):
#     n = len(arr)
#     for i in range(n):
#         count = 0
#         for j in range(n):
#             if arr[i] == arr[j]:
#                 count += 1
#         if count == 1:
#             return arr[i]



# sort - pair method
# def find_single(arr):
#     arr.sort()
#     n=len(arr)
#     for i in range(0 , n-1 , 2):
#         if arr[i] != arr[i+1]:
#             return arr[i]
#     return 


# HASH TABLE 
# def find_single(arr):
#     hash_table = {}

#     # Step 1: count frequency
#     for i in range(len(arr)):
#         num = arr[i]

#         if num in hash_table:
#             hash_table[num] += 1
#         else:
#             hash_table[num] = 1

#     # Step 2: find element with frequency 1
#     for key in hash_table:
#         if hash_table[key] == 1:
#             return key

#     return -1



# BIT MANIPULATION 
def find_single(arr):
    # arr.sort()
    result=0
    for num in arr:
        result^=num
    return result
print(find_single(arr= [5,4,4,5,3,3,1]))