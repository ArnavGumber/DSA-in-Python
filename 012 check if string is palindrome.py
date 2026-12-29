string = 'nitin'
# Check if this string is palindrone

def isPalindrome(s):
    i = 0
    ip = True
    while i < len(s)/2:
        if s[i] != s[-1-i]:
            ip = False
            break
        i += 1
    return ip

print(isPalindrome(string))

'''
Time: O(n)
Auxiliary Space: O(n)
'''