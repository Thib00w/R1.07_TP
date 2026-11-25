import os
import datetime as dtt

def is_file(path: str):
    return os.path.isfile(path)

def get_fileTime(path: str):
    date = dtt.datetime.fromtimestamp(os.path.getmtime(path))
    # return date
    return date.strftime("%d/%m/%Y %H:%M:%S") # formatage avec aide IA

def verif_file(path: str):
    if not is_file(path):
        return None
    return {'path': path, 'size': os.path.getsize(path), 'date': get_fileTime(path)}

path1 = "f1.txt"
path2 = "f2.txt"
path3 = "f3.txt"

print(f"test1 avec path = {path1}\n\t-> {verif_file(path1)}")
print(f"test2 avec path = {path2}\n\t-> {verif_file(path2)}")
print(f"test3 avec path = {path3}\n\t-> {verif_file(path3)}")