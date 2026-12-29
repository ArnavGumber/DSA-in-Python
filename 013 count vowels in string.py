string = 'I am Arnav'
# Count vowels in this string

def vowels(s: str):
    i = 0
    n = 0
    while i < len(s):
        sl = s[i].lower()
        if sl == 'a' or sl == 'e' or sl == 'i' or sl == 'o' or sl == 'u':
            n += 1
        i += 1
    return n

print(vowels(string))

'''
Time: O(n)
Auxiliary Space: O(n)
'''