
def longest_substring_length(s):

    first=second= 0
    best = 0
    n= len(s)
    seen = set()

    while(second<n):
        if s[second] not in seen:
            seen.add(s[second])
            second = second+1
        else:
            
            best = max(best, len(seen))
            seen.remove(s[first])
            first = first+1

    return max(best, len(seen))

if __name__ == '__main__':
    result = longest_substring_length("abc")
    print(result)