class House:
    def members(self):
        print("there are 4 members")
class Father(House):
    def head(self):
        print(" father is a head of the family") 
s1=Father()
s1.members()
s1.head()        
