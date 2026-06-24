

def show_all(player_list):
    header = f"{'ID':<6} | {'Tên cầu thủ':<18} | {'Tốc độ':<6} | {'Kỹ thuật':<8} | {'Ghi bàn':<7} | {'Điểm phong độ':<14} | {'Phân loại':<12}"
    print(header)
    print("="*len(header))
    for player in player_list:
        print(f"{player.id:<6} | {player.name:<18} | {player.speed_score:<6} | {player.technique_score:<8} | {player.goal_score:<7} | {player.average_score:<14} | {player.performance_type:<12}")
        
