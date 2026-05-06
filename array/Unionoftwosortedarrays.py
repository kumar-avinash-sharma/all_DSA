#  USING SET 
#  def sort(arr1,arr2):
#     s=set()

#     for i in range (len(arr1)):
#         s.add(arr1[i])

#     for i in range (len(arr2)):
#         s.add(arr2[i])

#  
#    return sorted(s)


# USING TWO POINTERS 

def union(arr1, arr2):
    arr1.sort()
    arr2.sort()

    i, j = 0, 0
    u = []

    while i < len(arr1) and j < len(arr2):

        if arr1[i] < arr2[j]:
            if not u or u[-1] != arr1[i]:
                u.append(arr1[i])
            i += 1

        elif arr1[i] > arr2[j]:
            if not u or u[-1] != arr2[j]:
                u.append(arr2[j])
            j += 1

        else:
            if not u or u[-1] != arr1[i]:
                u.append(arr1[i])
            i += 1
            j += 1

    # remaining elements
    while i < len(arr1):
        if not u or u[-1] != arr1[i]:
            u.append(arr1[i])
        i += 1

    while j < len(arr2):
        if not u or u[-1] != arr2[j]:
            u.append(arr2[j])
        j += 1

    return u


arr1 = [6,2,3,2,4]
arr2 = [2,3,5,4]

print(union(arr1, arr2))


#  used two pointers , the one value which is less is taken  inside the union and should
# not be already there , and interate i or j which was last inserted