# Write your solution here
def anagrams (str1,str2):
    str1_sorted = sorted(str1)
    str2_sorted = sorted(str2)
    return str1_sorted==str2_sorted

if __name__ == "__main__":
    anagrams("strin1","1strin")