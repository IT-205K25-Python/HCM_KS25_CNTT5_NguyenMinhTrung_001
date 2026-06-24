from util import find_by_id

def delete_player(player_list):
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
            comfirm = input("Bạn chắc chắn muốn xóa cầu thủ này không? (Y/N):").strip().upper()
            
            match comfirm:
                case "Y":
                    del player_list[index]
                    break
                case "N":
                    break
                case _:
                    print("Lựa chọn xóa không hợp lệ vui lòng nhập lại")        
    else:
        print("Không tìm thấy cầu thủ cần cập nhật")
        