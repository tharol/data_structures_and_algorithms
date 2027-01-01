
def group_anagrams(words):

    common_groups = {}

    for word in words:
        key = "".join(letter for letter in sorted(word))
        if key in common_groups:
            common_groups[key].append(word)
        
        else:
            common_groups[key] = [word]
    return list(common_groups.values())

if __name__ == '__main__':
    words = ["eat","tea","tan","ate","nat","bat"]

    print(group_anagrams(words))