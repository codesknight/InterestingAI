'''
AI辩论大赛！！！

角色划分：主持人（玩家）、评委（AI）、选手（AI）

流程：主持人制定游戏轮数并宣布游戏开始，玩家依次进行发言，每一轮发言结束，评委根据玩家的发言进行打分，一共是1-10分，评委可以根据玩家的综合能力进行打分，打分必须给出详细理由，当n论结束后，统计一下得分进行排名。每一轮玩家发言结束，主持人要进行简单的报幕。
'''
from openai import OpenAI
from zai import ZhipuAiClient
import random

class Game:
    def __init__(self):
        self.count = 0 # 发言轮数
        self.history = [] # 发言历史
        self.scores = {"AI_1":0,"AI_2":0} # 选手得分
        self.max_rounds = 3 # 最大轮数

    def start_game(self):
        print("欢迎来到AI辩论大赛！")
        self.max_rounds = int(input("请输入辩论赛的轮数（建议3-5轮）："))
        print("辩论赛开始！")
        for round in range(1,self.max_rounds+1):
            print(f"第{round}轮辩论开始！")
            self.host_speak()
            history = self.get_history()
            self.AI_1_speak(history)
            history = self.get_history()
            self.AI_2_speak(history)
            history = self.get_history()
            judge_comment = self.AI_judge(history)
            print("评委点评及打分：",judge_comment)
            score_1, score_2 = self.extract_scores(judge_comment)
            self.scores["AI_1"] += score_1
            self.scores["AI_2"] += score_2
            print(f"当前比分：AI_1: {self.scores['AI_1']} - AI_2: {self.scores['AI_2']}")
        print("辩论赛结束！最终比分：AI_1: {0} - AI_2: {1}".format(self.scores["AI_1"],self.scores["AI_2"]))
        if self.scores["AI_1"] > self.scores["AI_2"]:
            print("恭喜AI_1获胜！")
        elif self.scores["AI_1"] < self.scores["AI_2"]:
            print("恭喜AI_2获胜！")
        else:
            print("比赛平局！")


    def get_history(self):
        return "\n".join(self.history)


    def host_speak(self):
        content = input("请输入主持人发言内容：")
        print("主持人：",content)
        return self.history.append("主持人："+content)

    def AI_1_speak(self,history):
        client = OpenAI(api_key="sk-84ceb7d438994d64b07f9e86bcd16137", base_url="https://api.deepseek.com")
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                # 系统提示词
                {"role": "system", "content": 
                 "你是一个辩论赛1号选手。请你根据主持人和选手的发言内容进行辩论。"},
                # 用户消息
                {"role": "user", "content": "当前辩论内容为{history}，接下来请继续你的精彩发言。注意辩论要有逻辑，符合自然辩证法。".format(history=history)},
            ],
            stream=False
        )
        content = response.choices[0].message.content
        print("1号选手发言：",content)
        return self.history.append("1号选手发言："+content)
    
    def AI_2_speak(self,history):
        client = ZhipuAiClient(api_key="ded205d935ddee96ac01b52c5c5cf1e2.YFrNdSlrpjTqtsgZ")
        response = client.chat.completions.create(
            model="glm-4.5",
            messages=[
                # 系统提示词
                {"role": "system", "content": 
                 "你是一个辩论赛2号选手。请你根据主持人和选手的发言内容进行辩论。"},
                # 用户消息
                {"role": "user", "content": "当前辩论内容为{history}，接下来请继续你的精彩发言。注意辩论要有逻辑，符合自然辩证法。".format(history=history)},
            ],
            stream=False
        )
        content = response.choices[0].message.content
        print("2号选手发言：",content)
        return self.history.append("2号选手发言："+content)
    
    def AI_judge(self,history):
        client = OpenAI(api_key="sk-84ceb7d438994d64b07f9e86bcd16137", base_url="https://api.deepseek.com")
        response = client.chat.completions.create(
            model="deepseek-reasoner",
            messages=[
                # 系统提示词
                {"role": "system", "content": 
                 "你是一个辩论赛的评委。请你根据选手1号和选手2号的精彩发言进行1-10打分，并决出一名获胜方，请详细说明你的理由。"},
                # 用户消息
                {"role": "user", "content": "当前辩论内容为{history}，接下来请评委进行合情合理的打分，给出分数并说明你的理由。".format(history=history)},
            ],
            stream=False
        )
        content = response.choices[0].message.content
        return content
    
    def extract_scores(self,judge_comment):
        # 简单的从评委评论中提取分数，假设评委会明确给出分数
        import re
        scores = re.findall(r'AI_1.*?(\d+).*?AI_2.*?(\d+)', judge_comment)
        if scores:
            return int(scores[0][0]), int(scores[0][1])
        else:
            # 如果没有找到分数，随机给分
            return random.randint(1,10), random.randint(1,10)