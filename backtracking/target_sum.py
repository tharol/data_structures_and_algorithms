
def combinations_sum(nums,target):

    result = []
    path = []

    def backtrack(start):

        if sum(path) == target:
            result.append(path[:])
            return
        
        

        for i in range(start, len(nums)):  # fix 3: skip earlier numbers
            if sum(path)+nums[i]>target:
                return 
            path.append(nums[i])
            backtrack(i)                   # fix 2: i (not i + 1) allows reuse
            path.pop()

            
    backtrack(0)

    return result


if __name__ == '__main__':

    nums = [2,3,6,7]
    target = 7
    nums = [2,3,5]
    target = 4
    print(combinations_sum(nums,target))