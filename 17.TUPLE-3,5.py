t=()
n=int(input("Enter a size: "))
for i in range(n):
         x=int(input("Enter a number: "))
         t+=(x,)
c=0
for i in t:
         if i%10 in (3,5):
                  c+=1
print(c)

