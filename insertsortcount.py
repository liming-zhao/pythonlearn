def insertionSort(arr):
    # Write your code here
    lena = len(arr)
    count = 0
    for i in range(1,lena):
        key = arr[i]
        j = i-1
        
        while  j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j = j - 1
            count = count + 1
        arr[j+1] = key     
    return count


#input = [2,5,1,3,4]
input = [12, 15, 1, 5, 6, 14, 11]

res = insertionSort(input)
print(res)


            