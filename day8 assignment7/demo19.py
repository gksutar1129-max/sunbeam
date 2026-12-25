#Create a class Player with name.
#Create a class Team that contains multiple players.
#Add a method to display team members.

class Player :
    def __init__(self,name):
        self.name=name
    def print_details(self):
        print(f" player name : {self.name}")  
class Team :
       def __init__(self,team_name):
            self.teamnmae=team_name
            self.player=[]

            p1=Player("tanvi")    
            self.player.append(p1)

            p1=Player("gayatri")
            self.player.append(p1)  

       def output_details(self):
            for i in self.player:
                 print(f"Team name : {self.teamnmae}")
                 i.print_details()
                 print(f"--"*20)

c1=Team("mumbai_india")
c1.output_details()
          
