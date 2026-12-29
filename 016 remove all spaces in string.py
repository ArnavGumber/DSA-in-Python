string = 'Hi everyone, I am Arnav'
# Remove all spaces from this string

def rs(s):
    str_arr = list(s)
    i = 0
    position = 0

    while i < len(str_arr):
        if str_arr[i] != ' ':
            str_arr[position] = str_arr[i]
            position += 1
        i += 1

    remaining = i - position
    del str_arr[-remaining:]

    return ''.join(str_arr)

print(rs(string))

'''
Time: O(n)
Auxiliary Space: O(n)
'''