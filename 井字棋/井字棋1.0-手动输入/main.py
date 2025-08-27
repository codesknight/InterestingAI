from BoardGame import BoardGame

if __name__ == "__main__":
    game = BoardGame()
    print("井字棋游戏开始！")
    game.print_board()
    flag = 2  # 先手棋子

    while not game.game_over:
        print(f"玩家 {flag} 的回合，请输入行,列(0-2):")
        place = input("请输入行,列(0-2): ")  # row, col, player
        place = place.replace(" ", "").split(",")  # 去除空格并分割
        # 检查输入位置是否正确
        if len(place) != 2 or not all(p.isdigit() and 0 <= int(p) < 3 for p in place):
            print("输入无效，请输入格式为 '行,列' 的数字，范围在0-2之间。")
            continue
        
        row, col = map(int, place)
        
        if game.make_move(row, col, flag):
            game.print_board()
            
            # 检查是否有玩家获胜
            if game.check_winner():
                if game.winner:
                    print(f"玩家 {game.winner} 获胜！")
                else:
                    print("平局！")
                break
                
            flag = 2 if flag == 1 else 1  # 切换玩家
        else:
            print("该位置已被占用，请选择其他位置。")