from BoardGame import BoardGame
import random

if __name__ == "__main__":
    game = BoardGame()
    print("井字棋游戏开始！")
    game.print_board()
    flag = 1  # 先手棋子

    while not game.game_over:
        # 玩家1
        if flag == 1:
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
                flag = 2  # 切换玩家
            else:
                print("该位置已被占用，请选择其他位置。")
        
        # 玩家2
        elif flag == 2:
            print(f"玩家 {flag} 的回合:")
            # 获取所有空位置
            empty_positions = [(r, c) for r in range(3) for c in range(3) if game.board[r][c] == 0]
            
            # 如果有空位置，随机选择一个
            if empty_positions:
                row, col = random.choice(empty_positions)
                print(f"玩家 {flag} 选择了位置: {row},{col}")
            
                if game.make_move(row, col, flag):
                    game.print_board()
                    # 检查是否有玩家获胜
                    if game.check_winner():
                        if game.winner:
                            print(f"玩家 {game.winner} 获胜！")
                        else:
                            print("平局！")
                        break
                    flag = 1  # 切换玩家
                else:
                    print("该位置已被占用，请选择其他位置。")
            else:
                # 如果没有空位置，应该是平局
                if game.check_winner():
                    if game.winner:
                        print(f"玩家 {game.winner} 获胜！")
                    else:
                        print("平局！")
                    break