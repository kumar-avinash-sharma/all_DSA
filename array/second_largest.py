def second_largest(arr):
    if len(arr)<2:
        print ("the length is not enough")
    else:
     first = second = float('-inf')

    
     for num in arr:
            if num >first :
                second =first 
                first = num 

            elif num > second :
                second =num 

     return second 


arr=[123,326,12387,76543,912,37624]            
print (second_largest(arr))                
        
