print("^^^^^^^^TEXT ENCRYPTION TOOL^^^^^^^^^")
option=int(input("ENTER 1 FOR ENCRYPTION AND 2 FOR DECRYPTION : "))
def encryption():
    for i in stri:
        if (i==" "):
            print(" ",end="")
        elif (i.isdigit()):
            print(i,end="")
        else:
            asc=ord(i)
            asc=asc+key
            char=chr(asc)
            print(char,end="")
            
def decryption():
    for i in stri:
        if (i==" "):
            print(" ",end="")
        elif (i.isdigit()):
            print(i,end="")
        else:
            asc=ord(i)
            asc=asc-key
            char=chr(asc)
            print(char,end="")
    
stri=input("ENTER THE MESSAGE : ")
key=int(input("ENTER INTEGER FOR SHIFT : "))
print("----------------------------------------------------")
if option==1:
    encryption()
elif option==2:
    decryption()
else:
    print("INVALID CHOICE")