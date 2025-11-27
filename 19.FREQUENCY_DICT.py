l=[]
n=int(input('Enter a size: '))
for i in range(n):
         a=int(input('Enter a number: '))
         l.append(a)
d={}
for i in l:
         if i in d:
                  d[i]+=1
         else:
                  d[i]=1
for i in d:
         print(i,'appears',d[i],'times')

         
