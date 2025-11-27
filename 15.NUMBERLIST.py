l=[]
n=int(input("Enter a size :"))
for i in range(n):
         o=int(input("Enter a number :"))
         l.append(o)
m=[]
for i in l:
         if i>0:
                  m.append(1)
         elif i<0:
                  m.append(-1)
         elif i==0:
                  m.append(0)
print (m)


