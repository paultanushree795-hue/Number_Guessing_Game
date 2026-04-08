# Write a class Train which has methods to book ticket,get status(no)
# of seats and get fare information  of running under Indian
# Railway

from random import randint

class Train:
    
    def __init__(self,trainNo):
        
        self.trainNo = trainNo
        
    def book(self,fro,to):
        
        print(f"Ticket is booked from {fro} to {to} for TrainNo. {self.trainNo}")
        
    def getStatus(self):
        
        print(f"TrainNo: {self.trainNo} is running on time")
        
    def getFare(self,fro,to):
        
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {randint(3056,8907)}")
        
t = Train(5678) 

t.book("Sealdah","Krishnanagar")

t.getStatus()

t.getFare("Sealdah","Kanchrapara")