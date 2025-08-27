class BoardGame():
    def __init__(self):
        """初始化棋盘3*3"""
        self.board = [[0 for _ in range(3)] for _ in range(3)]
        self.game_over = False
        self.winner = None

    def print_board(self):
        """打印棋盘"""
        print("当前棋盘:")
        for row in self.board:
            print(' '.join(str(cell) for cell in row))
        print()  # 空行

    def make_move(self, row, col, flag):
        """
            在棋盘上进行一次移动：
            row, col 位置
            flag = 1  玩家
            flag = 2  电脑
        """
        if self.board[row][col] == 0:
            self.board[row][col] = flag
            return True
        return False
    
    def check_winner(self):
        """检查是否有玩家获胜"""
        # 检查行
        for row in range(3):
            if self.board[row][0] != 0 and self.board[row][0] == self.board[row][1] == self.board[row][2]:
                self.game_over = True
                self.winner = self.board[row][0]
                return True
        
        # 检查列
        for col in range(3):
            if self.board[0][col] != 0 and self.board[0][col] == self.board[1][col] == self.board[2][col]:
                self.game_over = True
                self.winner = self.board[0][col]
                return True
        
        # 检查对角线
        if self.board[0][0] != 0 and self.board[0][0] == self.board[1][1] == self.board[2][2]:
            self.game_over = True
            self.winner = self.board[0][0]
            return True
        
        if self.board[0][2] != 0 and self.board[0][2] == self.board[1][1] == self.board[2][0]:
            self.game_over = True
            self.winner = self.board[0][2]
            return True
        
        # 检查是否平局（棋盘已满且无获胜者）
        if all(cell != 0 for row in self.board for cell in row):
            self.game_over = True
            return True
        
        return False