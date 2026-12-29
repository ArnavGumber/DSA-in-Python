string = 'Arnav'
# Reverse this string

## Method 1 - slicing
def rev(s):
    return s[::-1]

## Method 2 - two pointers approach
def rev2(s):
    str_arr = list(s)
    left = 0
    right = len(str_arr)-1
    while left < right:
        str_arr[left], str_arr[right] = str_arr[right], str_arr[left]
        left += 1
        right -= 1
    return ''.join(str_arr)

print(rev2(string))

'''
Time: O(n)
Auxiliary Space: O(n)
'''