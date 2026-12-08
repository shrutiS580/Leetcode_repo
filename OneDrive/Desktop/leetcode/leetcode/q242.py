def isAnagram(s, t):
    if len(s) != len(t):
        return False

    return sorted(s) == sorted(t)

s = "anagram"
t = "nagaram"

print(isAnagram(s, t))