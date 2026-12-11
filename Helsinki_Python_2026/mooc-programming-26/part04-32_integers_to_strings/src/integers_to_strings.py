# Write your solution here
def formatted (user_list:list):
    new_list = []
    for i in range(0,len(user_list)):
        new_list.append(user_list[i])
        new_list[i] = f"{new_list[i]:.2f}"
    return new_list
if __name__=="__main__":
    my_list = [1.234, 0.3333, 0.11111, 3.446]
    new_list = formatted(my_list)
    print(new_list)
