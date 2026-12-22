class Family:
    def members(self):
        print("family have 4 members")
class Father:
    def head(self):
        print("father  is the head of my family")
class Mother(Family,Father):
    pass
s1=Mother()
s1.members()
s1.head()          