# Lambda  accepts one number and returns True if number is even otherwise False

CheckEven = lambda No : (No%2== 0)    
    
def main():                           
   Value =int(input("Enter Number:"))

   Ret = CheckEven(Value)  
            
   if(Ret==True):
      print("True")
   else: 
      print("False")

if __name__ =="__main__":
   main()   