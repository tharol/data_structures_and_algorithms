
def is_palindrome(arr):

    n = len(arr)
    left = 0
    right = n-1

    while left<=right:
       
        if arr[left] !=arr[right]:
            return False
        left = left+1
        right = right -1
    return True


if __name__ == '__main__':
    result= is_palindrome("madam")
    print(result)