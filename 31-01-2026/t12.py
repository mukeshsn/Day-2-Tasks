a=int(input())
b=0
c=[500,200,100,50,20,10,1]
for i in c:
    b=b+(a//i)
    a=a%i
print(b)
