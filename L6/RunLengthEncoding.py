def run_length_encoding(text : str):
    if text == "":
        return ""

    result = ""
    contor = 1
    for i in range(1,len(text)):
        if text[i] == text[i-1]:
            contor += 1
        else:
            result += (text[i-1]+str(contor))
            contor = 1
    result += text[-1] + str(contor)
    return result

while True:
    text = input("Introdu un text: ")
        
    print(run_length_encoding(text))

    x = input("Vrei sa continui(y/n): ")
    if x == "n" or x == "N":
        break
    else:
        pass
