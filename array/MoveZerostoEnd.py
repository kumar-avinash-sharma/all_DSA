# BRUTE_FORCE 
# def zeros (arr):
#     if len(arr) == 0:
#         print("undefined length ")
#         return

#     n =len(arr)
#     new_arr =[]

#     for i in range(n):
#         if arr[i] != 0:
#             new_arr.append(arr[i])

#     for i in range( len(new_arr)):
#         arr[i] = new_arr[i]
#         # but by now the original array is chanegd then how in the next step the new_arr and original array have different len 
#     for i in range (len(new_arr) , len(arr)):
#         arr[i]=0

#     return arr


# TWO_POINTER 
# def zeros (arr):
#     j=0
#     for i in range(0, len(arr)):
#         if arr[i] != 0:
#             arr[i] , arr[j] = arr[j] , arr[i]
#             j+=1
        
#     return arr

# OR MORE OPTIMIZED 
#  def zeros (arr):
#     j=0
#     for i in range(0, len(arr)):
#         if arr[i] != 0:
#             if i!=j:
#               arr[i] , arr[j] = arr[j] , arr[i]
#               j+=1
        
#     return arr














print(zeros([0,1,3,0,5,6,7]))

         
            