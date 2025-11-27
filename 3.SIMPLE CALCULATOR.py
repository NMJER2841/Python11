t1 = int(input("Enter your first number ="))
t2 = int(input("Enter your second number ="))
print ("1.Addition\n2.Subtraction\n3.Multiplication\n4.Division")
ch = int(input("Choose 1 / 2 / 3 / 4 : "))

if ch==1 :
         print ("Sum =", t1+t2)

elif ch==2 :
         print ("Difference =", t1-t2)

elif ch==3 :
         print ("Product =", t1*t2)

elif ch==4 :
         print ("Quotient =", t1/t2)

else :
         print ("INVALID CHOICE")

         
