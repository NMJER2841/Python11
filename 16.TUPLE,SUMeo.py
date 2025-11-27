t=()
n=int(input("Enter a size:"))
for i in range (n):
         x=int(input("Enter a number:"))
         t+=(x,)
o=e=0
for i in t:
         if i%2==0:
                  e+=i
         else :
                  o+=i
print ("Sum of even numbers =",e)
print ("Sum of odd numbers =",o)

