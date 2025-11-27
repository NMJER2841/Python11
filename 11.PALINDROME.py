n=input("Enter a word: ")
a=0
b=len(n)-1
f=0
while a<=b:
         if n[a]!= n[b]:
                  f=1
                  break
         a+=1
         b-=1
if f==0:
         print ("PALINDROME")
else :
         print ("NOT A PALINDROME")


