
def bubble_sort(arr):
    
    if arr:
        
        n = len(arr)
        for i in range(0,n-1):

            for j in range(i+1,n):
                
                if arr[i]>arr[j]:
                    
                    temp = arr[j]
                    arr[j] = arr[i]
                    arr[i] = temp
            
        return arr
    else:
        return None
if __name__ == '__main__':
    arr = [1,2,3,4,5,1,3,1,6]
   
    result = bubble_sort(arr)
    print(result)