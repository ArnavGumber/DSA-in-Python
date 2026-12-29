string = 'Hi, my name is Arnav'
# Count frequency of each character

def count_freq(s):
    str_arr = list(string.lower())
    chars = {}

    for char in str_arr:
        if chars.get(char) == None:
            chars[char] = 1
        else:
            chars[char] += 1
    return chars


print(count_freq(string))

'''
Time: O(n)
Auxiliary Space: O(n)
'''