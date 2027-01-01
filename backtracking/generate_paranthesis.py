
def generate_parenthesis(n):

    result = []
    path = []


    
    def backtrack():

        if len(path) == 2*n :
            result.append("".join(path)) 
            return

        for item in ["(",")"]:
            if item == "(" and path.count("(") == n:
                continue                           # all opening brackets used
            if item == ")" and path.count(")") == path.count("("):
                continue                           # nothing open to close

            path.append(item)
            backtrack()
            path.pop()

    backtrack()
    return result

if __name__ == '__main__':

    n = 1

    print(generate_parenthesis(n))