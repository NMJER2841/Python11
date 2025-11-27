l=list()
n=int(input("Number of names ="))
for i in range(n):
         s=input("Enter a name :")
         l.append(s)
c=0
for m in l:
         if len(m)<=4:
                  c+=1
print(c)

