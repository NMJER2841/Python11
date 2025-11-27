a=int(input("Enter your first number ="))
b=int(input("Enter your second number ="))
c=int(input("Enter your third number ="))

if b<a :
         a,b = b,a

if c<a :
         a,b,c = c,a,b

elif c<b :
         b,c = c,b

print (a,b,c)



