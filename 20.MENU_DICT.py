d=dict()
n=int(input('Enter number of employees: '))
for i in range(n):
         k=int(input('Employee number: '))
         v=input('Employee name: ')
         d[k]=v
while True:
         print('1.Key\n2.Value\n3.items\n4.Search\n5.Delete\n6.Delete last item\n7.Dictionary\n8.Exit')
         c=int(input('Enter your choice: '))
         if c==1:
                  print(d.keys())
         elif c==2:
                  print(d.values())
         elif c==3:
                  print(d.items())
         elif c==4:
                  s=int(input('Search: '))
                  if s in d:
                           print(d[s])
                  else:
                           print('Not Found')
         elif c==5:
                  e=int(input('Delete: '))
                  if e in d:
                           del d[s]
                           print('deleted')
                  else:
                           print('Not found')
         elif c==6:
                  print(d.popitem(),'deleted')
         elif c==7:
                  print(d)
         elif c==8:

                  break
         else:
                  print('INVALID CHOICE')
