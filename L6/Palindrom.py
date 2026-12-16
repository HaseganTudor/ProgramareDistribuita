def is_palindrom(prop : str):
    invers = prop[::-1]
    strip = prop.strip()
    final = strip.lower()

    return final == invers

while True:
    text = input("Introdu un text: ")
    if is_palindrom(text):
        print("Este palindrom")
    else:
        print("Nu este palindrom")

    x = input("Vrei sa continui(y/n): ")
    if x == "n" or x == "N":
        break
    else:
        pass
