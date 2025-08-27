import requests
import json
from zai import ZhipuAiClient

class Gobang:
    def __init__(self):
        self.board = [[0 for _ in range(15)] for _ in range(15)]
        self.game_over = False
        self.winner = None

    def print_board(self):
        """打印棋盘，使用更友好的显示方式"""
        # 打印列号
        print("   " + " ".join(f"{i:2}" for i in range(15)))
        print("   " + "--" * 15 + "-")
        
        for i, row in enumerate(self.board):
            # 使用不同符号表示不同棋子
            display_row = []
            for cell in row:
                if cell == 0:
                    display_row.append(" ·")  # 空位
                elif cell == 1:
                    display_row.append(" ●")  # 玩家棋子
                else:
                    display_row.append(" ○")  # 电脑棋子
            
            # 打印行号和棋盘内容
            print(f"{i:2}|" + "".join(display_row) + "|")
        
        print("   " + "--" * 15 + "-")
        print()

    def get_board(self):
        """返回当前棋盘状态"""
        return self.board

    def make_move(self, row, col, flag):
        """
        在棋盘上进行一次移动：
        row, col 位置
        flag = 1  玩家
        flag = 2  电脑
        返回：是否成功落子
        """
        if (0 <= row < 15 and 0 <= col < 15 and 
            self.board[row][col] == 0 and not self.game_over):
            self.board[row][col] = flag
            # 检查是否获胜
            if self.check_winner(row, col, flag):
                self.game_over = True
                self.winner = flag
            return True
        return False
    
    def check_winner(self, row, col, flag):
        """
        检查指定位置落子后是否获胜
        返回：是否获胜
        """
        # 检查的四个方向：水平、垂直、左上到右下对角线、右上到左下对角线
        directions = [
            [(0, 1), (0, -1)],   # 水平
            [(1, 0), (-1, 0)],   # 垂直
            [(1, 1), (-1, -1)],  # 左上到右下
            [(1, -1), (-1, 1)]   # 右上到左下
        ]
        
        for dir_pair in directions:
            count = 1  # 当前位置已经有一个棋子
            
            # 检查每个方向对的两个相反方向
            for dx, dy in dir_pair:
                temp_row, temp_col = row, col
                
                # 沿着一个方向计数连续的相同棋子
                for _ in range(4):  # 最多再检查4个位置
                    temp_row += dx
                    temp_col += dy
                    
                    if (0 <= temp_row < 15 and 0 <= temp_col < 15 and 
                        self.board[temp_row][temp_col] == flag):
                        count += 1
                    else:
                        break
            
            # 如果任意方向有5个连续棋子，则获胜
            if count >= 5:
                return True
        
        return False

    def is_board_full(self):
        """检查棋盘是否已满"""
        for row in self.board:
            if 0 in row:
                return False
        return True

    def reset_game(self):
        """重置游戏"""
        self.board = [[0 for _ in range(15)] for _ in range(15)]
        self.game_over = False
        self.winner = None

    def glm_move(self, board):
        """
        使用GLM AI进行移动决策
        返回：AI选择的落子位置 (row, col)
        """
        try:
            client = ZhipuAiClient(api_key="ded205d935ddee96ac01b52c5c5cf1e2.YFrNdSlrpjTqtsgZ")
            
            # 创建系统提示词，专门针对五子棋
            system_prompt = """
            你是一个专业的五子棋AI。棋盘是15x15网格，你是玩家2（棋子标记为2），我是玩家1（棋子标记为1）。
            游戏规则：双方轮流在空格（用0表示）中落子，率先将五个相同标记连成一线（横、竖或斜）者获胜。
            
            你的任务：
            1. 分析当前棋盘状态，计算出最佳落子位置
            2. 如果玩家有三个棋子连成一线，必须立即堵截
            3. 如果你有四个棋子连成一线，立即完成胜利
            4. 优先构建自己的攻击线，同时防守玩家的潜在威胁
            5. 考虑中心控制和棋盘整体布局
            
            棋盘坐标范围：行和列都是0-14
            每次回复只需要告诉我你下的位置，格式是：row,col
            例如：7,7 或 0,14
            """
            
            # 创建用户消息
            user_message = f"""
            当前棋盘状态（15x15）：
            {self.format_board_for_ai(board)}
            
            轮到你下（玩家2，标记为2），请分析棋盘并告诉我最佳落子位置。
            只返回坐标，格式：行,列
            """
            
            response = client.chat.completions.create(
                model="glm-4.5",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.1,  # 降低随机性，更确定性
                max_tokens=10
            )
            
            # 解析AI的响应
            ai_response = response.choices[0].message.content.strip()
            print(f"AI响应: {ai_response}")
            
            # 提取坐标
            if ',' in ai_response:
                row, col = ai_response.split(',')
                row = row.strip()
                col = col.strip()
                
                # 验证是否为数字
                if row.isdigit() and col.isdigit():
                    row_int = int(row)
                    col_int = int(col)
                    
                    # 验证坐标范围
                    if 0 <= row_int < 15 and 0 <= col_int < 15:
                        if self.board[row_int][col_int] == 0:
                            return row_int, col_int
            
            # 如果AI响应无效，使用备用策略
            print("AI响应无效，使用备用策略")
            return self.simple_ai_move()
            
        except Exception as e:
            print(f"AI调用出错: {e}")
            return self.simple_ai_move()

    def format_board_for_ai(self, board):
        """将棋盘格式化为更易读的字符串供AI分析"""
        lines = []
        for i, row in enumerate(board):
            row_str = f"{i:2}: " + " ".join(str(cell) for cell in row)
            lines.append(row_str)
        return "\n".join(lines)

    def simple_ai_move(self):
        """
        简单的AI策略作为fallback
        优先在中心区域和已有棋子周围落子
        """
        # 如果有获胜机会，优先选择
        for i in range(15):
            for j in range(15):
                if self.board[i][j] == 0:
                    # 模拟落子检查是否能获胜
                    self.board[i][j] = 2
                    if self.check_winner(i, j, 2):
                        self.board[i][j] = 0  # 恢复棋盘
                        return i, j
                    self.board[i][j] = 0  # 恢复棋盘
        
        # 如果玩家有获胜机会，优先阻止
        for i in range(15):
            for j in range(15):
                if self.board[i][j] == 0:
                    self.board[i][j] = 1
                    if self.check_winner(i, j, 1):
                        self.board[i][j] = 0  # 恢复棋盘
                        return i, j
                    self.board[i][j] = 0  # 恢复棋盘
        
        # 优先在中心区域和已有棋子周围落子
        priority_positions = []
        for i in range(15):
            for j in range(15):
                if self.board[i][j] == 0:
                    # 计算权重：靠近中心和有相邻棋子的位置权重更高
                    weight = 0
                    # 中心权重
                    center_dist = abs(i-7) + abs(j-7)
                    weight += max(0, 14 - center_dist)
                    
                    # 检查周围是否有棋子
                    for dx in [-1, 0, 1]:
                        for dy in [-1, 0, 1]:
                            if dx == 0 and dy == 0:
                                continue
                            ni, nj = i + dx, j + dy
                            if 0 <= ni < 15 and 0 <= nj < 15 and self.board[ni][nj] != 0:
                                weight += 5
                    
                    priority_positions.append((weight, i, j))
        
        # 选择权重最高的位置
        if priority_positions:
            priority_positions.sort(reverse=True)
            return priority_positions[0][1], priority_positions[0][2]
        
        # 如果所有位置都被占用（理论上不会发生）
        return 7, 7

