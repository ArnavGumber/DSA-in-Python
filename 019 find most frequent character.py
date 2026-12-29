string = 'Hi everyone, I am Arnav'
# Find most frequent character in this string

def most_freq_char(s: str):
    str_list = list(s.lower())
    chars = {}
    max = {
        'char': [],
        'num': 0
    }
    for elem in str_list:
        if elem == ' ':
            continue
        if chars.get(elem) == None:
            chars[elem] = 1
        else:
            chars[elem] += 1

        if chars[elem] > max['num']:
            max['num'] = chars[elem]
            max['char'] = [elem]
        elif chars[elem] == max['num']:
            max['char'].append(elem)

    return max

print(most_freq_char(string))

'''
Time: O(n)
Auxiliary Space: O(n)
'''