word = input("Please type in a string: ")
substring = input("Please type in a substring: ")
ocurrences = 0
index = 0
while True:
    if substring in word:
        ocurrences+=1
        if ocurrences == 2:
            print(f"The second occurrence of the substring is at index {index + word.find(substring)}.")
            break
        index = word.find(substring)+len(substring)
        word = word[word.find(substring)+len(substring):]
    else:
        print("The substring does not occur twice in the string.")
        break