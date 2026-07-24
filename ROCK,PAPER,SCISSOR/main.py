import random
print("*************************** ROCK PAPER SCISSOR *****************************")
score=0
count=0
play='Y'
while(play=='Y' or play=='y'):
    choice=input("ENTER ROCK , PAPER OR SCISSOR :")
    options=['ROCK','SCISSOR','PAPER']
    comp_choice=random.choice(options)
    print("COMPUTER CHOICE : ",comp_choice.capitalize())
    print("YOUR CHOICE : ",choice.capitalize())
    if (choice=='ROCK' and comp_choice=='SCISSOR') or (choice=='PAPER' and comp_choice=='ROCK')  or (comp_choice=='PAPER' and choice=='SCISSOR'):
        print("YOU WIN")
        score+=1
        print("YOUR SCORE AFTER ",count,"ROUNDS IS : ",score)
    elif (choice==comp_choice):
        print("IT'S A DRAW")
    elif choice.upper() not in options:
        print("INVALID OPTIONS !")
    else:
        print("COMPUTER WINS")
    play=input("DO YOU WANT TO PLAY MORE Y/N :")
    count=count+1
    