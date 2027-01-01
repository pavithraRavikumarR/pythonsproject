#Array creation 
e=[50,56,78,93,100]
n=int(input("Enter number of element you want to fit into array:"))
while n!=0:
    s=int(input("enter elements in ascending order:"))
    e.append(s)
    n-=1

#Bubble sort
a=[5,2,8,1]
for i in range(len(a)-1):
    for j in range(len(a)-1):
        if a[j]>a[j+1]:
            a[j],a[j+1] = a[j+1],a[j]
print(a)

