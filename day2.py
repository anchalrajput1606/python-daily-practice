# sum of even numbers

i = int(input("enter a number:- "))
sum=0
for j in range(1,i+1):
    if j%2==0:
        sum=sum+j
        print(sum)
