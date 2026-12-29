string = 'Hello World!'
# Find first non-repeating character from this string

def ffnrc(s):
    str_arr = list(s)
    chars = []

    for char in str_arr:
        if char not in chars:
            chars.append(char)
        else:
            return char
    return None

print(ffnrc(string))