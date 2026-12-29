array = [1, 4, 3, 3, 1]
# Check if this array is palindrome

def isPalindrome(arr):
    isP = True
    i = 0
    while i < len(arr)/2:
        if arr[i] != arr[-i-1]:
            isP = False
            break
        i += 1
    return isP

print(isPalindrome(array))

'''
Time Complexity: O(n)
Auxiliary Space: O(1)
'''