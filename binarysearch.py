b=[10,20,30,40,50,60,70,80,90,100]
k=int(input("enter the key to search:"))
l=0
r=len(b)-1
middle = (l+r)//2
while True:
    middle = (l+r)//2
    if b[middle]==k:
        print("key found",b[middle])
        break
    elif b[middle]>k:
        r=middle-1

    elif b[middle]<k:
        l=middle+1