
def reverse_sring(s):

    if not s:
        return ""
    return s[-1]+reverse_sring(s[:-1])

if __name__ == '__main__':
    s ="srl"
    result = reverse_sring(s)
    print(result)
   