import math
def printpowerset(set,setsize):
    powsetsize=(int) (math.pow(2,setsize))
    counter=0
    j=0
    num=0

    for counter in range(0,powsetsize):
        for j in range(0,setsize):
            if ((counter &(1<<j)) >0):
                print(set[j],end="")
        num+=1
        print("")

    print("size of power set : ",num)

size=int(input("Enter size of array : "))
set=[]
for i in range(0,size):
    n=int(input("Enter the element : "))
    set.append(n)

printpowerset(set,len(set))