from BoardGame import BoardGame

if __name__ == "__main__":
    game = BoardGame()
    print("井字棋游戏开始！")
    game.print_board()
    flag = 2  # 先手棋子

    while not game.game_over:
        # 玩家1
        if flag == 1:
            print(f"玩家 {flag} 的回合:")
            row, col = game.deepseek_move(game.get_board())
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
                flag = 2  # 切换玩家
            else:
                print("该位置已被占用，请选择其他位置。")
        
        # 玩家2
        elif flag == 2:
            print(f"玩家 {flag} 的回合:")
            row, col = game.glm_move(game.get_board())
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