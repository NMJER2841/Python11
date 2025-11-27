a=int(input("a = "))
b=int(input("b = "))
c=int(input("c = "))
d= b**2-4*a*c

if d>0 :
         print ("Roots are REAL")
         r1 = (-b+d**0.5/2*a)
         r2 = (-b-d**0.5/2*a)
         print ("Root 1 =",r1,"Root 2 =",r2)

elif d==0 :
         print ("Roots are EQUAL")
         print ("Root =", -b/2*a)

else :
         print ("Roots are IMAGINARY")




