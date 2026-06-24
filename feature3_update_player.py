from util import find_by_id

def update_player(player_list):
    id = None
    while True:
        id = input("Nhập mã cầu thủ cần tìm: ")
        if(id == ""):
            print("Mã cầu thủ không được để trống vui lòng nhập lại")
            continue
                        
        break
    index = find_by_id(player_list, id)
    
    if(index != -1):
        while True: 
            speed_score = None
            technique_score = None
            goal_score = None
            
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
            
        player_list[index].update_student(speed_score, technique_score, goal_score)
        
    else:
        print("Không tìm thấy cầu thủ cần cập nhật")
        