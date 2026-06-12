###abstrach

class  vehicle:
    def start(self):
        print("Car is started")
        
    def stop(self):
        print("car is stop")
     
    def fule_type(self):
        print("petrol")
        
class Car(vehicle):
    def start(self):
        pass


class Bike(vehicle):
    def stop(self):
        pass
    
class  Tesla(vehicle):
    def start(self):
        pass
    
    
    
    
 #object created   
    
T = Tesla()   
T.fule_type()   
T.start()             
T.stop()


B = Bike()
B.fule_type()
B.start()
B.stop()


C= Car()
C.start()
C.fule_type()
C.stop()