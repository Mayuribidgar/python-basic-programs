# Lambda  accepts one number and returns True if number is Odd otherwise False

CheckOdd = lambda No : (No%2== 1)    
    
def main():                           
   Value =int(input("Enter Number:"))

   Ret = CheckOdd(Value)  
            
   if(Ret==True):
    
      print("True")
   else: 
      print("Flase")

if __name__ =="__main__":
   main()   