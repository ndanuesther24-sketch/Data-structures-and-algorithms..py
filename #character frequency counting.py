#character frequency counting.py

#using a dictionary to count the frequency of characters in a string
def char_frequency(s):
    freq ={}
    for char in s:
        if char in freq:
            freq[char] =+1
            else:
                freq[char] = 1
    return freq
text = "hello"
frequency_dict = char_frequency_dict(text)
print(frequency_dict)

#using dict.get ()
def char_frequency_dict_get(s)
    freq = {}
    for char in s:
        freq[char] = freq.get(char,0) + 1
        return freq
    text = "hello"
frequently_dict_get = char_frequency_dict_get(text)
print(frequency_dict_get)

#using collections import counter
from collections import counter
def char_frequency_counter(s):
    return dict(counter(s))
    text = "hello"
    frequency_counter =char_frequency_counter(text)
    print (frequency_counter)