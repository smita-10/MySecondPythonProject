import os
import can
 
#from class123 import personclass as p2
from class123 import personclass
from class123 import classcar as scar 
from class123 import learningcar

p1 = personclass.Person("Anvi")
p1.printme()
#raje =p2.Person("Anup",25)
#raje.printme()

#p2 = personclass.Person("Anup", 34)
#p3 = personclass.Person("Smita", 34)


c1 = scar.car()
c1.add_carconfig("black", 24)
c1.displycar()

myvolvocar = scar.car()

myvolvocar.colour="pink"
myvolvocar.weight=10000

myvolvocar.displycar()
 
p4 = learningcar.mirror("two","tree")
#p4.printme()
result = p4.printme()
print(result)

myseats= learningcar.seat()
myseats.color="blue"
myseats.seatnumber=9

#myseats.display() 
result = myseats.display()
print(result)





    
