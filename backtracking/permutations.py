
def create_permutations(nums):

    result = []
    path = []
    
    def backtrack():

        if len(path)==len(nums):
            result.append(path[:])
            return

        for num in nums:
            if num in path:
                continue
            path.append(num)
            backtrack()
            path.pop()
    backtrack()


    return result

if __name__ == '__main__':
    arr = [1,2,3]
    print(create_permutations(arr))
