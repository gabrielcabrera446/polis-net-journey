# Write your solution here
def palindromes (user_string):
    string_backwards = ""
    for i in range(1,len(user_string)+1):
        string_backwards += user_string[-i]
    return string_backwards == user_string
# Note, that at this time the main program should not be written inside
# if __name__ == "__main__":
# block!
def main ():
    while True:
        user_string = input("Please type in a palindrome: ")
        if palindromes(user_string):
            print(f"{user_string} is a palindrome!")
            break
        else:
            print("that wasn't a palindrome")
main()
