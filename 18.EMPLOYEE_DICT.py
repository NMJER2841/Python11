d={}
n=int(input('Enter a range: '))
for i in range(n):
         k=int(input('Employee number: '))
         v1=input('Employee name:')
         v2=int(input('Salary: '))
         v3=int(input('Phone number: '))
         d[k]=[v1,v2,v3]
s=int(input('Search: '))
if s in d:
         print(d[s])
else:
         print('Not Found')

