from openai import OpenAI
from zai import ZhipuAiClient
import random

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

    def get_board(self):
        """返回当前棋盘状态"""
        return self.board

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

    # AI 相关代码
    def ai_move(self):
        """简单的AI移动策略：选择第一个空位"""
        for row in range(3):
            for col in range(3):
                if self.board[row][col] == 0:
                    return row,col

    # 强化学习相关代码
    def ai_move_rl(self):
        """强化学习AI移动策略：随机选择一个空位"""
        empty_cells = [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == 0]
        if empty_cells:
            return random.choice(empty_cells)
        return None

    # Deepseek
    def deepseek_move(self,board):
        client = OpenAI(api_key="sk-84ceb7d438994d64b07f9e86bcd16137", base_url="https://api.deepseek.com")
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                # 系统提示词
                {"role": "system", "content": 
                 "你是一个井字棋大师。请你跟用户下井字棋。棋盘是3*3的。你是2，用户是1。"
                "游戏规则是：只要横竖或斜线有三个相同的棋子连成一条线即为胜利，你必须想办法获得比赛的胜利。每次回复只需要"
                "告诉我你下的位置，格式是 row,col，比如 0,2"},
                # 用户消息
                {"role": "user", "content": "当前棋盘为{board}，轮到你下，请告诉我你下的位置".format(board=board)},
            ],
            stream=False
        )
        row,col = response.choices[0].message.content.split(',')
        return int(row),int(col)
    
    # GLM
    def glm_move(self,board):
        client = ZhipuAiClient(api_key="ded205d935ddee96ac01b52c5c5cf1e2.YFrNdSlrpjTqtsgZ")
        # Create chat completion
        response = client.chat.completions.create(
            model="glm-4.5",
            messages=[
                {"role": "system", "content": 
                "你是一个井字棋AI，棋盘为3x3网格。你是玩家2（棋子标记为2），我是玩家1（棋子标记为1）。游戏规则是双方轮流在空格中落子（空格用0表示），率先将三个标记连成一线（横、竖或斜）者获胜。你的任务是分析当前棋盘状态{board}，计算出最佳落子位置。如果玩家已经两个棋子已经连成一线，那么你需要进行堵截。如第一行出现[1,1,0]，你需要在0,2的位置落子[1,1,2]。如果你有两颗棋子连成一线如[2,2,0]，你需要尽快下第三个子完成胜利[2,2,2]。每次回复只需要告诉我你下的位置，格式是 row,col，比如 0,2".format(board=board)},
                # 用户消息
                {"role": "user", "content": "当前棋盘状态为{board}，轮到你下，请告诉我你下的位置".format(board=board)},
            ]
        )
        row,col = response.choices[0].message.content.split(',')
        return int(row),int(col)