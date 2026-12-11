# Write your solution here
def all_the_longest (user_list:list):
    longest = user_list[0]
    for i in range(1,len(user_list)):
        if len(user_list[i])>len(longest):
            longest = user_list[i]
    user_list.remove(longest)
    all_longest = [longest]
    for i in range(0,len(user_list)):
        if len(user_list[i]) == len(longest):
            all_longest.append(user_list[i])
    return all_longest
if __name__ == "__main__":
    my_list = ["first", "second", "fourth", "eleventh"]

    result = all_the_longest(my_list)
    print(result) # ['eleventh']