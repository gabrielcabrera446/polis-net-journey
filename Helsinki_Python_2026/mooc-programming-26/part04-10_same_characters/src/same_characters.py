# Write your solution here
def same_chars(string1,loc1,loc2):
    if loc1 < 0 or loc1>=len(string1) or loc2 <0 or loc2>=len(string1):
        return False
    if string1[loc1]==string1[loc2]:
        return True
    else:
        return False

# You can test your function by calling it within the following block
if __name__ == "__main__":
    print(same_chars("coder", 1, 2))