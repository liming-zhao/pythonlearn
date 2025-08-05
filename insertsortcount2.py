def insertionSort(arr):
    # Write your code here
    lena = len(arr)

    newarr =  [(val,i) for i,val in enumerate(arr)] 
    sortednewarr = sorted(newarr, key = lambda x:x[0])
    print(sortednewarr)
    res = [val[1] for val in sortednewarr]
    
    count = 0
    for i in range(lena):
        if sortednewarr[i][1] > i:
            count = count + sortednewarr[i][1] - i
    


    print(res)
    return count
    
    #count = 0

    # for i in range(1,lena):
    #     key = arr[i]
    #     j = i-1
    #     while  j >= 0 and arr[j] > key:
    #         arr[j+1] = arr[j]
    #         count = count + 1
    #         j = j - 1
    #     arr[j+1] = key     
    # return count


#input = [2,5,1,3,4]
input = [12, 15, 1, 5, 6, 14, 11]
res = insertionSort(input)
print(res)


            