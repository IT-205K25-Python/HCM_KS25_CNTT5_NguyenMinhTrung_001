from class_player import Player
from feature1_add_palyer import add_player
from feature2_show_all import show_all

class PlayerManager:
    def __init__(self):
        self.players = [
            Player(
                id = 'PL001', name = "Cristiano Ronaldo", speed_score = 9, technique_score = 8, goal_score = 9
            )
        ]
        
    def add_players(self):
        add_player(self.players)
        
    def show_all(self):
        show_all(self.players)
        
    