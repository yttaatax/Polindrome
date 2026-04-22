def is_polindrome(s):
    s_without = s.replace(" ", "")
    s_lower = s_without.lower()
    return s_lower == s_lower[::-1]
s = input()
result = is_polindrome(s)
print(result)