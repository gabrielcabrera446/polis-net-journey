# Write your solution here
def first_word(sent):
    i=0
    word=""
    while True:
        if sent[i]==" ":
            break
        word+=sent[i]
        i+=1
    return word
def second_word(sent):
    i=0
    c = sent.find(" ")
    word = ""
    sent = sent[c+1:]
    while True:
        if len(sent)>len(word) and sent[i]==" " or i>=len(sent):
            break
        word+=sent[i]
        i+=1
    return word
def last_word(sent):
    i=0
    word=""
    while " " in sent:
        c = sent.find(" ")
        sent = sent[c+1:]
    while True:
        if i>=len(sent):
            break
        word+=sent[i]
        i+=1
    return word
          
# You can test your function by calling it within the following block
if __name__ == "__main__":
    sentence = "first second"
    print(first_word(sentence))
    print(second_word(sentence))
    print(last_word(sentence))