def est_palindrome(txt: str):
    cp_txt = ""
    for char in txt:
        if char.isalpha() :
            cp_txt += char
    cp_txt = cp_txt.lower()
    taille = len(cp_txt) // 2
    for i in range(taille):
        if cp_txt[i] != cp_txt[-i-1]:
            return False
    return True

if __name__ == "__main__":
    txt = input("Entrer un mot ou une phrase : ")
    if est_palindrome(txt):
        print("C'est un palindrome !")
    else:
        print("Ce n'est pas un palindrome !")