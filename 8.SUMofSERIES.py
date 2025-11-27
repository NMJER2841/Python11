n=int(input("Enter a limit: "))
x=int(input("Enter a value for x: "))
s=0
f=1
for i in range (1,n+1):
         f=f*i
         s+=x**i/f
print ("Sum =",s)
