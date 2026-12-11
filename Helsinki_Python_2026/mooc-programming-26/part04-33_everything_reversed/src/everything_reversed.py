# Write your solution here
def everything_reversed (user_list:list):
    new_list =[]
    for i in range(0,len(user_list)):
        word=user_list[i]
        new_list.append(word[::-1])
    new_list_reversed = []
    for i in range(1,len(new_list)+1):
        new_list_reversed.append(new_list[-i])
    return new_list_reversed
if __name__=="__main__":
    my_list = ["abc"]
    new_list = everything_reversed(my_list)
    print(new_list)