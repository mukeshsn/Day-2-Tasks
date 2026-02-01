a=int(input())
b=False
for i in range(3):
    c=int(input())
    if c==a:
        b=True
if b:
    print("ACCESS GRANTED")
else:
    print("CARD BLOCKED")
