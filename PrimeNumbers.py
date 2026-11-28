#Checking whether a number is prime
 
n=int(input("enter a number"))
i=2
count=1
while(i**2<=n):
    if(n%i==0):
        count+=1
        if(n/i!=i):
            count+=1
    i=i+1
    
if(count>=3):
    print("It is not a prime number")
else:
    print("It is a prime number")



