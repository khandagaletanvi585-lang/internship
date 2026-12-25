#Create a class Player with name.
#Create a class Team that contains multiple players.
#Add a method to display team members.
class player:
    def __init__(self):
        self.p_name=None
    def input_details(self):
        self.p_name=str(input("enter the player name : "))
    def display_details(self):
        print(f"player name = {self.p_name}")
class team:
    def __init__(self,player_list):
        self.p_list=player_list
    def input_d(self):
        for p in self.p_list:
            p.input_details()
    def display_all_details(self):
        for p in self.p_list:
            p.display_details()
p1=player()
p2=player()
player_list=[p1,p2]
t1=team(player_list)
t1.input_d()
t1.display_all_details()
