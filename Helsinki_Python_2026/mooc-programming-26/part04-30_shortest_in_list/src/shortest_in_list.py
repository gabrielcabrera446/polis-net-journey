# Write your solution here
def shortest (user_list:list):
    short = user_list[0]
    for i in range(1,len(user_list)):
        if len(user_list[i])<len(short):
            short = user_list[i]
    return short
if __name__ == "__main__":
    my_list = ["first", "second", "fourth", "eleventh"]

    result = shortest(my_list)
    print(result)