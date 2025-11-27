l=list()
n=int(input("Enter a size: "))
for i in range(n):
         x=eval(input("Enter a number: "))
         l.append(x)
s=eval(input("Search a number: "))
for i in range(n):
         if l[i]==s:
                  print("Found at location ",i+1)
                  break
else :
         print("Not found")


