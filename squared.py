def squared(text,number):
    aux1 = text
    index = number
    while index > 0:
        c = number
        word = ""
        while c >= len(text):
            word = word + aux1
            c-=len(aux1)
            if aux1!=text:
                aux1=text
        if c>0:
            word+=aux1[0:c]
            aux1 = aux1[c:]
        print(word)
        index-=1

if __name__ == "__main__":
    squared("ab",3)