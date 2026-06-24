from class_player import Player
from util import find_by_id
from feature1_add_palyer import add_player
from feature2_show_all import show_all
from feature3_update_player import update_player
from feature4_delete_player import delete_player
from feature5_search_player import search_player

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
        
    def update_players(self):
        update_player(self.players)
        
    def delete_player(self):
        delete_player(self.players)
        
    def search_player(self):
        search_player(self.players)
        
    