import random
import string

def otp():
    return random.randint(1000,9999)
def password():
    count=int(input("HOW MANY PASSWORDS DO YOU WANT : "))
    length=int(input("ENTER THE LENGTH OF PASSWORD : "))
    upper=input("SHOULD THE PASSWORD CONTAINS UPPERCASE Y/N :")
    lower=input("SHOULD THE PASSWORD CONTAINS LOWERCASE Y/N : ")
    number=input("SHOULD THE PASSWORD CONTAIN NUMBERS : ")
    symbol=input("SHOULD THE PASSWORD CONTAIN SYMBOLS Y/N : ")
    characters=""
    password=""
    if (upper=='Y' or upper=='y'):
        characters+=string.ascii_uppercase
    if (lower=='Y' or lower=='y'):
        characters+=string.ascii_lowercase
    if (number=='Y' or number=='y'):
        characters+=string.digits
    if(symbol=='Y' or symbol=='y'):
        characters+=string.punctuation
    for i in range(count):
        for i in range(length):
            password+=random.choice(characters)
        print("GENERATED PASSWORD : ",password)
        password=""
print("TYPE 1 FOR OTP")
print("TYPE 2 FOR PASSWORD")
choice=int(input("ENTER 1 OR 2 : "))
if(choice==1):
    print(otp())
elif(choice==2):
    password()