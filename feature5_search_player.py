
def search_player(player_list):
    name = input("Nhập tên cầu thủ cần tìm kiếm: ").strip().upper()
    is_found = False
    for player in player_list:
        if(player.name.upper().find(name) == name):
            print(f"{player.id:<6} | {player.name:<18} | {player.speed_score:<6} | {player.technique_score:<8} | {player.goal_score:<7} | {player.average_score:<14} | {player.performance_type:<12}")
            is_found = True
            
    if(not is_found):
        print("Không tìm thấy cầu thủ phù hợp!")
        
        
str = "Hello"
str.find
