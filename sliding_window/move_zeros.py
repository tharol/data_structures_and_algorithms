def move_zeros(arr):

    first = 0                             # moved by us, inside the if
    for second in range(len(arr)):        # moved by the loop
        if arr[second] != 0:
            arr[first], arr[second] = arr[second], arr[first]
            first += 1

    

   
    return arr

if __name__ == '__main__':
    arr = [1,2,0,4,0,6,7]
    result = move_zeros(arr)
    print(result)