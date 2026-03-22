def list():
    my_first_list=[1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(my_first_list)
    my_first_list.append(10)
    print(my_first_list)
    my_first_list[0]="Taksha"
    print(my_first_list)
    del my_first_list[0]
    print(my_first_list)
    my_first_list.insert(0,1)
    print(my_first_list)
    for i in my_first_list:
        print(i)
def add():
    a=[1,2,3]
    b=[4,5,6]
    c=[7,8,9]
    d=a+b+c
    for i in d:
        print (i)
def large():
    list=[2,4,1,7,6,5]
    temp=list[0]
    for i in list:
        if temp>i:
            temp=i
    print(temp)
def dict():
    team={"wk":"Sanju", "batsmen":"Virat (bro)ccohli", "opener":"Rohit Sharma","Bowler":"Boomrah"}
    print(team)
    print(team["wk"])
    del team["wk"]
    print(team)
    team ["batsmen"]="Chris gayle"
    print(team)
    team ["Allrounder"]="Hardik Pandya"
    print(team)
def practice():
    a=[]
    a=input("Enter a sentence: ")
    words=a.split()
    wordcount={}
    for word in words:
        word=word.lower()
        if word in wordcount:
            wordcount[word]+=1
        else:
            wordcount[word]=1
    print(wordcount)
practice()
