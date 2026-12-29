string = 'Hello everyone'
# Count uppercase and lowercase characters in this string

def count_up_low(s: str):
    i = 0
    u = 0
    l = 0
    while i < len(s):
        if s[i].lower() != s[i]:
            u += 1
        elif s[i].upper() != s[i]:
            l += 1
        i += 1
    return {
        'Uppercase': u,
        'Lowercase': l
    }

print(count_up_low(string))

'''
Time: O(n)
Auxiliary Space: O(1)
'''