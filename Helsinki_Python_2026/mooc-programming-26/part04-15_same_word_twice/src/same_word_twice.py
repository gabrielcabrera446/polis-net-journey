# Write your solution here
words = []
count = 0
while True:
    user_word = input("Word: ")
    if user_word in words:
        print(f"You typed in {count} different words")
        break
    words.append(user_word)
    count+=1