
def longest_consecutive_subsequence(nums):

    seen = set(nums)
    best = 0
    for num in seen:
        if num-1 not in seen:
            length = 1
            while num+length in seen:
                length = length+1
            
            best = max(best,length)
    
    return best

    

if __name__ == '__main__':

    print(longest_consecutive_subsequence([100,4,200,1,3,2]))