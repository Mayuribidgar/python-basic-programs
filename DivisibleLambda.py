# Lambda  accepts one number and returns True if number is even otherwise False

Divisible = lambda No : (No%5== 0)    
    
def main():                           
   Value =int(input("Enter Number:"))

   Ret = Divisible(Value)  
            
   if(Ret==True):
      print("True")
   else: 
      print("False")

if __name__ =="__main__":
   main()   