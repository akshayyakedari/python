##Finding number od digits in a number

n=int(input("enter a number"))
count=0

while n!=0:
    i=n%10
    print(i)
    count+=1
    n=n//10
print("Number of digits are",count)



##Reversing of a number

x=int(input("enter a number"))
rev=0
while x!=0:
    j=x%10
    rev=rev*10+j
    x=x//10
print(rev)
    