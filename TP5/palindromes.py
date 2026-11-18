def est_palindrome(txt: str):
    taille = int(len(txt)/2)
    for i in range(taille):
        if txt[i] != txt[-i+1]:
            return False
    return True

