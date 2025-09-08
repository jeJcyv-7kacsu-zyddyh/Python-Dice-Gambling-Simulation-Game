import random
import sys

def choice(): # 這個函式處理玩家的下注選擇
    while True:
        Player=input("請輸入投注項目:")
        # 定義下注選項及對應的數字標識
        options = {
            "1": ("大", 1),
            "大": ("大", 1),
            "2": ("小", 2),
            "小": ("小", 2),
            "3": ("基數", 3),
            "基數": ("基數", 3),
            "4": ("偶數", 4),
            "偶數": ("偶數", 4),
            "5": ("兩顆相同", 5),
            "兩顆相同": ("兩顆相同", 5),
            "6": ("三顆相同", 6),
            "三顆相同": ("三顆相同", 6),
            "7": ("三連號", 7),
            "三連號": ("三連號", 7),
        }
        if Player in options: # 如果玩家的輸入在可選項中，返回對應的數字標識
            name, bet=options[Player]
            print(f"您下注了[{name}]")
            return bet
        else: # 若玩家輸入錯誤，要求重新輸入
            print("下注項目, 輸入錯誤, 請重新輸入")

def quantity(Total): # 這個函式處理玩家的下注金額
    while True:
        try:
            Amount=int(input("請輸入投注金額:")) # 讓玩家輸入下注金額
            if Amount<=Total: # 檢查下注金額是否小於等於玩家目前的資金
                print(f"下注金額:[{Amount}]")
                return Amount
            else: # 反之下注金額超過玩家目前的資金
                print("下注金額超過您的資金, 請重新輸入")
        except ValueError: # 若玩家輸入非數字，提示錯誤
            print("下注金額, 輸入錯誤, 請輸入數字")

def get(total, amount, money): # 這個函式處理玩家贏得下注的情況，更新資金
    print(f"恭喜你, 獲得了{int(amount)}元")
    total-=money
    total+=amount
    return total

def loss(total, amount): # 這個函式處理玩家失敗的情況，更新資金
    print(f"很可惜, 你猜錯了, 損失了{amount}元")
    total-=amount
    return total

def game(): # 遊戲主函式
    # 遊戲說明
    print("骰子遊戲說明:\n骰子數量為三顆\n一開始玩家擁有1000元,沒錢即遊戲結束\n下注金額不得大於自身擁有金錢\n\n"
    "下注選項及倍率:\n<1>大(11~18)*1.5\n<2>小(3~10)*1.5\n<3>基數*1.5\n<4>偶數*1.5\n<5>兩顆相同*2\n<6>三顆相同*3\n<7>三連號*5\n"
    "============================")

    Total=1000 # 玩家初始資金為1000元

    while Total>0:
        print("擁有資金:", int(Total)) # 顯示玩家當前擁有的資金
        bet=choice() # 讓玩家選擇下注項目
        Amount=quantity(Total) # 讓玩家輸入下注金額
        money=Amount # 儲存下注金額

        dice=[] # 用來儲存三顆骰子的結果
        for a in range(1,4):
            data=random.choice(range(1,7)) # 隨機生成1~6的數字作為骰子的點數
            print(f"第{a}顆骰子擲出了:", data)
            dice.append(data)

        # 計算三顆骰子的總和
        sum_dice=sum(dice)

        # 以下是根據玩家的下注來進行判斷，並且根據情況更新資金
        if bet==1 or bet==2:
            if sum_dice>=11: # 若總和大於等於11，為"大"
                print(f"總和是{sum_dice}:[大]")
                if bet==1:
                    Total=get(Total, Amount*1.5, money)
                else:
                    Total=loss(Total, Amount)
            else: # 反之總和小於等於10，為"小"
                print(f"總和是{sum_dice}:[小]")
                if bet==2:
                    Total=get(Total, Amount*1.5, money)
                else:
                    Total=loss(Total, Amount)
        if bet==3 or bet==4:
            if sum_dice%2!=0: # 若總和為"基數"
                print(f"總和是{sum_dice}:[基數]")
                if bet==3:
                    Total=get(Total, Amount*1.5, money)
                else:
                    Total=loss(Total, Amount)
            else: # 反之總和為"偶數"
                print(f"總和是{sum_dice}:[偶數]")
                if bet==4:
                    Total=get(Total, Amount*1.5, money)
                else:
                    Total=loss(Total, Amount)
        if bet==5 or bet==6:
            unique=set(dice) # 找出骰子中不重複的點數
            if len(unique)<len(dice): # 如果有重複的骰子
                for a in unique:
                    count=dice.count(a) # 計算某個點數出現的次數
                    if count==3 and bet==6: # "三顆相同"
                        print(f"骰子擲出了{count}次[{a}]")
                        Total=get(Total, Amount*3, money)
                    elif count==2 and bet==6:
                        Total=loss(Total, Amount)
                    elif count>1 and bet==5: # "兩顆相同"
                        print(f"骰子擲出了{count}次[{a}]")
                        Total=get(Total, Amount*2, money)
            else:
                Total=loss(Total, Amount)

        if bet==7:
            sort=sorted(dice) # 將骰子點數進行排序
            if sort==list(range(sort[0], sort[0]+3)): # 若是"三連號"
                Total=get(Total, Amount*5, money)
            else:
                Total=loss(Total, Amount)

    if Total==0:
        print("資金歸零 遊戲結束") # 當玩家資金歸零時，顯示遊戲結束訊息
        last=input("請問是否要繼續遊玩(y/n):")
        if last=="y" or last=="Y":
            game() # 如果玩家選擇繼續遊玩，重新開始遊戲
        else:
            sys.exit("感謝遊玩") # 如果選擇退出，結束遊戲

# 開始遊戲
game()