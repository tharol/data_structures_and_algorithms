
def second_largest(arr):
    largest =float('-inf')
    second = float('-inf')

    for num in arr:
        
        if num >largest:
            second = largest
            largest = num
        else:
            if num >second and num!=largest:
                second = num
        
    return None if second == float('-inf') else second

if __name__ == '__main__':
    arr = [1,2,3,4,5,1,3,1,6]
    result = second_largest(arr)
    print(result)
    print(second_largest([10, 5, 8, 20, 15]) )