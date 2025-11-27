n=int(input("Enter a number: "))
a=int(input("Enter a digit :"))
c=0
temp=n
while n>0:
         if n%10==a:
                  c+=1
         n=n//10
print (c)



         
