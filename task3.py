class Father:
    def property(self):
        print("Property")
        
    def business(self):
         print("business")  
         
         
class Son(Father):
    def study(self):
        print("Stydy well")
        
class Daughter(Father):
    def dancre(self):
        print("good dancer")
        
class Grandchild(Son,Daughter):
    def gaming(self):
        print("gamming habit like PUBG, Freefire.")
                          


Object = Grandchild()
object.gaming()
object.dance()
object.study()