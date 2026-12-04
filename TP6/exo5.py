def clear_char(txt):
    cp_txt = ""
    txt = txt.lower()  
    for char in txt:
        if char in "éèëê":
            cp_txt += "e"
        elif char in "àâä":
            cp_txt += "a"
        elif char == "ç":
            cp_txt += "c"
        elif char in "öô":
            cp_txt += "o"
        elif char in "ïî":
            cp_txt += "i"
        elif char in "ùûü":
            cp_txt += "u"
        elif char.isalpha():
            cp_txt += char
    return cp_txt

def est_palindrome(txt: str):
    cp_txt = clear_char(txt)
    taille = len(cp_txt) // 2
    for i in range(taille):
        if cp_txt[i] != cp_txt[-i-1]:
            return False
    return True


print(clear_char("àçéè"))
