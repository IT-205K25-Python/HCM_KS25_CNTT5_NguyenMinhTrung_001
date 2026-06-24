from class_player import Player
def add_player(player_list):
    while True:
        id = input("Nhập mã cầu thủ: ")
        if(id == ""):
            print("Mã cầu thủ không được để trống vui lòng nhập lại")
            continue
        
        is_found = False
        for player in player_list:
            if(player.id == id):
                print("Mã cầu thủ không được trùng vui lòng nhập lại")
                is_found = True
                break
            
        if(is_found):
            continue
        
        break
    
    while True:
        name = input("Nhập tên cầu thủ: ")
        if(name == ""):
            print("Tên cầu thủ không được để trống vui lòng nhập lại")
            continue
        
        break
    
    while True: 
        try:
            speed_score = int(input("Nhập vào điểm tốc độ của cầu thủ: "))
            
        except ValueError:
            print("Tốc độ cầu thủ không hợp lệ vui lòng nhập lại")
            continue
        
        else:
            if(speed_score < 0 or speed_score > 10):
                print("Điểm tốc độ phải nằm trong khoảng từ 0 đến 10 vui lòng nhập lại")
                continue
            break
        
    while True: 
        try:
            technique_score = int(input("Nhập vào điểm kỹ thuật của cầu thủ: "))
            
        except ValueError:
            print("Điểm kỹ thuật cầu thủ không hợp lệ vui lòng nhập lại")
            continue
        
        else:
            if(technique_score < 0 or technique_score > 10):
                print("Điểm kỹ thuật phải nằm trong khoảng từ 0 đến 10 vui lòng nhập lại")
                continue
            break
        
    while True: 
        try:
            goal_score = int(input("Nhập vào điểm bàn thắng của cầu thủ: "))
            
        except ValueError:
            print("Điểm ghi bàn cầu thủ không hợp lệ vui lòng nhập lại")
            continue
        
        else:
            if(goal_score < 0 or goal_score > 10):
                print("Điểm ghi bàn phải nằm trong khoảng từ 0 đến 10 vui lòng nhập lại")
                continue
            break
        
    new_player = Player(
        id = id,
        name = name,
        speed_score = speed_score,
        technique_score = technique_score,
        goal_score = goal_score,
        
    )
    
    return new_player