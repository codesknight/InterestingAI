from Gobang import Gobang
# 主函数
if __name__ == "__main__":
    game = Gobang()
    print("五子棋游戏开始！")
    print("玩家使用 ●，电脑使用 ○")
    game.print_board()
    
    # 选择先手
    print("请选择先手：")
    print("1. 玩家先手")
    print("2. 电脑先手")
    choice = input("请输入选择(1或2): ").strip()
    
    if choice == "1":
        current_player = 1  # 玩家先手
        print("玩家先手")
    else:
        current_player = 2  # 电脑先手
        print("电脑先手")
    
    while not game.game_over:
        # 玩家回合
        if current_player == 1:
            print(f"玩家回合，请输入落子位置 (行,列，范围0-14):")
            
            try:
                input_str = input("请输入行,列: ").strip()
                row, col = map(int, input_str.replace(" ", "").split(","))
                
                if not (0 <= row < 15 and 0 <= col < 15):
                    print("输入无效，行列范围应为0-14")
                    continue
                
                if game.make_move(row, col, current_player):
                    game.print_board()
                    current_player = 2  # 切换玩家
                else:
                    print("该位置已被占用或无效，请选择其他位置。")
                    
            except (ValueError, IndexError):
                print("输入格式错误，请使用格式：行,列 (例如：7,7)")
        
        # 电脑回合
        else:
            print("电脑回合，AI正在思考...")
            row, col = game.glm_move(game.get_board())
            print(f"电脑选择了位置: {row},{col}")
            
            if game.make_move(row, col, current_player):
                game.print_board()
                current_player = 1  # 切换玩家
            else:
                print("AI选择的位置无效，重新选择...")
                # 如果AI选择的位置无效，使用备用策略
                row, col = game.simple_ai_move()
                if game.make_move(row, col, current_player):
                    print(f"备用策略选择位置: {row},{col}")
                    game.print_board()
                    current_player = 1
        
        # 检查游戏状态
        if game.game_over:
            if game.winner == 1:
                print("恭喜！玩家获胜！")
            else:
                print("电脑获胜！")
            break
        elif game.is_board_full():
            print("棋盘已满，平局！")
            break
    
    print("游戏结束！")