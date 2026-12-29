str1 = 'abdc'
str2 = 'cdab'
# Check if these two strings are anagrams

def anagram(s1, s2):
    if len(s1) != len(s2):
        return False
    l1 = list(s1)
    l2 = list(s2)
    isAnagram = True
    i = len(l1) - 1
    while i >= 0:
        elem = l1.pop()
        if elem in l2:
            l2.remove(elem)
        else:
            isAnagram = False
            break
        i -= 1
    return isAnagram

print(anagram(str1, str2))

'''
Time: O(n^2)
Auxiliary Space: O(n)
'''