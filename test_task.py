import re


def is_strong_password(password:str)->bool:
    if len(password)>=8 and re.findall(r'[A-Z]',password) and re.findall(r'[a-z]',password) and re.findall(r'\d',password) and re.findall(r'\W',password) and not re.findall(r'[\s]',password):
        return True
    return False

def test_valid_password():
    assert is_strong_password("Python9$129s")
    assert not is_strong_password("strongpass8@j")

def access_content(password):
    if is_strong_password(password):
        content()
    else:
        print("please Provide the Strong Password")

def content():
    print("Python is the number one programming language in the world")

password = "Seshu@4592h"
access_content(password)


