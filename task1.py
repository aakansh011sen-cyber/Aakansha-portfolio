
class Employee:
    __salary = 50000
    
    def increment(self):
        self.__salary += 10000
        print("increment salary")
        
    def deduct(self):
        self.__salary -= 500
        print("dedcuted salary")
        
    def get_salary(self):
        print("salary") 
        
        
        
  ##obj
g= Employee()
g.get_salary()
g.deduct()
g.increment()


s= Employee()
s.deduct()
s.increment()
s.increment()         
        
            