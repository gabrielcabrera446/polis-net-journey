# Write your solution here
def length_of_longest (user_list:list):
    longest = user_list[0]
    for i in range(1,len(user_list)):
        if len(user_list[i])>len(longest):
            longest = user_list[i]
    return len(longest)
if __name__ == "__main__":
    my_list = ["first", "second", "fourth", "eleventh"]

    result = length_of_longest(my_list)
    print(result)