
def add_list(arr):
    
    if len(arr)>1:
     
        return arr[0]+add_list(arr[1:])
    else:
       
        return arr[0] if arr else 0

if __name__ =='__main__':
    result = add_list([1])

    print(result)