def reverse_words(prop : str):
    if prop == "":
        return
    cuv = prop.split()
    cuv_inv = cuv[::-1]
    return " ".join(cuv_inv)
while True:
    text = input("Introdu un text: ")

    print(reverse_words(text))
    x = input("Vrei sa continui(y/n): ")
    if x == "n" or x == "N":
        break
    else:
        pass
