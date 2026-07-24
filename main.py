import json
import time
print("^^^^^^^^^^^^^^^^^^^^^^^^^^^^^QUIZ APPLICATION^^^^^^^^^^^^^^^^^^^^^^^^^^^^")
name=input("YOUR NAME : ")
f=open("QUIZ_APPLICATION\questions.json","r")
data=json.load(f)
f.close()
f=open("QUIZ_APPLICATION\leaderboard.json","r")
lead_data=json.load(f)
total_score=0
f.close()
players={}
ch='y'
newdict={}
while(ch=='Y' or ch=='y'):
    choice=input("ENTER THE TOPIC YOU WANT THE QUIZ FROM (TOPICS : HISTORY , MATHS , POLITICS , SCIENCE ) : ")
    if choice.upper() in ("HISTORY" , "MATHS" , "POLITICS" , "SCIENCE"):
        keys=list(lead_data.keys())
        if choice in ("Science","SCIENCE","science"):
            s_score=0
            for i in data["Science"]:
                print(i["question"])
                for j in i["options"]:
                    print(j)
                ans=input("YOUR ANSWER : ")
                if (ans.upper())==i["answer"]:
                    print("CORRECT ANSWER !")
                    s_score+=1
                    total_score+=1
                else:
                    print("BETTER LUCK NEXT TIME !")
                    print("CORRECT ANSWER IS : ",i["answer"])
            print("SCORE IS : ",s_score)   
            keys=list(lead_data.keys())
            if name in keys:
                if int(lead_data[name]["Science"])<s_score:
                    newdict=lead_data[name]
                    newdict["Science"]=str(s_score)
            else:
                newdict["Science"]=str(s_score)
            
        elif choice in ("Politics","POLITICS","politics"):
            p_score=0
            for i in data["Politics"]:
                print(i["question"])
                for j in i["options"]:
                    print(j)
                ans=input("YOUR ANSWER : ")
                if (ans.upper())==i["answer"]:
                    print("CORRECT ANSWER !")
                    p_score+=1
                    total_score+=1
                else:
                    print("BETTER LUCK NEXT TIME !")
                    print("CORRECT ANSWER IS : ",i["answer"])
            print("SCORE IS : ",p_score) 
            if name in keys:
                if int(lead_data[name]["Politics"])<p_score:
                    newdict=lead_data[name]
                    newdict["Politics"]=str(p_score)
            else:
                newdict["Politics"]=str(p_score)
            
        elif choice in ("Maths","MATHS","maths"):
            m_score=0
            for i in data["Mathematics"]:
                print(i["question"])
                for j in i["options"]:
                    print(j)
                ans=input("YOUR ANSWER : ")
                if (ans.upper())==i["answer"]:
                    print("CORRECT ANSWER !")
                    m_score+=1
                    total_score+=1
                else:
                    print("BETTER LUCK NEXT TIME !")
                    print("CORRECT ANSWER IS : ",i["answer"])
            print("SCORE IS : ",m_score)  
            if name in keys:
                if int(lead_data[name]["Maths"])<m_score:
                    newdict=lead_data[name]
                    newdict["Maths"]=str(m_score)
            else:
                newdict["Maths"]=str(m_score)
                
        elif choice in ("History","HISTORY","history"):
            h_score=0
            for i in data["Indian History"]:
                print(i["question"])
                for j in i["options"]:
                    print(j)
                ans=input("YOUR ANSWER : ")
                if (ans.upper())==i["answer"]:
                    print("CORRECT ANSWER !")
                    h_score+=1
                    total_score+=1
                else:
                    print("BETTER LUCK NEXT TIME !")
                    print("CORRECT ANSWER IS : ",i["answer"])
            print("SCORE IS : ",h_score)  
            if name in keys:
                if int(lead_data[name]["History"])<h_score:
                    newdict=lead_data[name]
                    newdict["History"]=str(h_score)
            else:
                newdict["History"]=str(h_score)
        newdict["Total Score"] =str(total_score)
        ch=input("DO YOU WANT TO PLAY AGAIN : ")
    else:
        print("INVALID CHOICE")

f=open("QUIZ_APPLICATION\leaderboard.json","w")
lead_data[name]=newdict
json.dump(lead_data,f,indent=4)
f.close()
sorted_leaderboard=sorted(
    lead_data.items(),
    key=lambda x: int(x[1]["Total Score"]),
    reverse=True
)
print("^^^^^^^^^^LEADERBOARD^^^^^^^^^^^^")
items = list(lead_data.items())
for name,scores in sorted_leaderboard:
    print(name, ":", scores["Total Score"],"                       |")
    