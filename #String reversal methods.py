#String reversal methods

#Method 1:Using slicing
str ="hello world"
reverse_slicing =str[::-1]


#Method 2 :Using a loop
def reverse_string (s):
    reversed_string = ""
    for char in s :
        reversed_string = char + reversed_string
        return reversed_string

#Method 3 Using built-in reversed () function
def reverse_builtin(s):
    return ''.join(reversed)(s)
str ="hello world"
reverse_builtin = reverse_builtin(str)
print reverse_builtin

#Using recursion
def reverse_recursion(s):
    if len(s) <=1:
        return (s)
        else :
            return reverse_recursive(s)[1:]) + s[0]

str ="hello world"
reverse_recursive = reverse_recursive_recursive(str)
print(reverse_recursive)
