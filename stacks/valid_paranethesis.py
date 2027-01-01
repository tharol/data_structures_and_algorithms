
def valid_parenthesis(s):
    
    stack = []
    closing_brackets = {"}":"{","]":"[",")":"("}

    for i in s:
        if i in closing_brackets:
            if stack:
                bracket = stack.pop()
            else:
                return False
            if bracket!=closing_brackets[i]:
                return False
        else:
            stack.append(i)
    
    if len(stack)>0:
        return False
    else:
        return True

if __name__ == '__main__':
    s = "{[]}"

    print(valid_parenthesis(s))