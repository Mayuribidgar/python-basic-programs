# lambda function which accepts three numbers and returns largest number


Largest= lambda No1,No2,No3 : No1 if(No1>No2) &(No1>No3)else(No2 if No2>No3 else No3)
 
def main():                           
   No1 =int(input("Enter Number:"))
   No2 =int(input("Enter Number: "))
   No3 =int(input("Enter Number: "))

   Ret = Largest(No1,No2,No3)  
 
   print(" Largest Number is:",Ret)

if __name__ =="__main__":
   main()    