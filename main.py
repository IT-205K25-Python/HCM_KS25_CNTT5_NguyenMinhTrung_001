from class_player_manager import PlayerManager

pm = PlayerManager()

def main():
    while True:
        print("MENU".center(50, "="))
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Thêm cầu thủ mới")
        print("3. Cập nhật thông tin cầu thủ")
        print("4. Xóa cầu thủ")
        print("5. Tìm kiếm cầu thủ")
        print("6. Thoát")
        print("="*50)
        
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case '1':
                pm.show_all()
            case '2':
                pm.players.append(pm.add_players())
            case '3':
                pm.update_players()
            case '4':
                pm.delete_player()
            case '5':
                pm.search_player()
            case '6':
                print("Cảm ơn bạn đã sử dụng chương trình quản lý cầu thủ bóng đá")
                break
            case _:
                print("Lựa chọn chức năng không hợp lệ vui lòng nhập lại")
                
if __name__ == "__main__":
    main()