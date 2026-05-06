# finding element in an array which occurs more than n/2 times
# BRUTE FORCE 

# def find(arr):
#     n=len(arr)
#     for i in range (n):
#         count=0
#         for j in range (n):
#             if arr[i]==arr[j]:
#                 count+=1
#         if count>n//2:
#             return arr[i]
#     return

# USE HASHING    CANT UNDERSTAND 
# USE SORTING 

# def find(arr):
#     arr.sort()
#     return arr[len(arr)//2]

# USE MOORE'S VOTING ALGORITHM
# def find(arr):
#     count=1
#     elem=0
#     n=len(arr)
#     for i in range (n):
#         if count==0:
#             elem=arr[i]
#             count+=1
#         elif elem == arr[i]:
#             count+=1
#         elif elem!=arr[i]:
#             count-=1
#     return elem
        



print(find([3,2,2,3,4,1,1,1,1,1,1]))
        