import random
from collections import Counter
from itertools import combinations

# 牌型名稱對應
RANK_NAMES = {
    8: "同花順", 7: "四條", 6: "葫蘆", 5: "同花", 
    4: "順子", 3: "三條", 2: "兩對", 1: "一對", 0: "高牌"
}

def fmt(cards):
    """將牌面顯示為 AJQK 格式"""
    res = []
    for s, v in cards:
        val_map = {14: "A", 13: "K", 12: "Q", 11: "J"}
        res.append(f"{s}{val_map.get(v, v)}")
    return " ".join(res)

def evaluate_5_cards(hand):
    values = sorted([c[1] for c in hand], reverse=True)
    suits = [c[0] for c in hand]
    val_counts = Counter(values)
    # 依照出現次數排序，再依照點數大小排序
    sorted_items = sorted(val_counts.items(), key=lambda x: (x[1], x[0]), reverse=True)
    weight = [x[0] for x in sorted_items]
    
    is_flush = len(set(suits)) == 1
    unique_vals = sorted(val_counts.keys(), reverse=True)
    is_straight = (len(unique_vals) == 5 and (unique_vals[0] - unique_vals[4] == 4)) or \
                  (set(unique_vals) == {14, 5, 4, 3, 2})
    
    # 判定牌型
    if is_straight and is_flush: rank = 8
    elif sorted_items[0][1] == 4: rank = 7
    elif sorted_items[0][1] == 3 and sorted_items[1][1] == 2: rank = 6
    elif is_flush: rank = 5
    elif is_straight: rank = 4
    elif sorted_items[0][1] == 3: rank = 3
    elif sorted_items[0][1] == 2 and sorted_items[1][1] == 2: rank = 2
    elif sorted_items[0][1] == 2: rank = 1
    else: rank = 0
    
    return (rank, weight, RANK_NAMES[rank])

def get_best_hand(cards):
    best = (-1, [], "")
    for combo in combinations(cards, 5):
        score, weight, name = evaluate_5_cards(combo)
        if (score, weight) > (best[0], best[1], ""):
            best = (score, weight, name)
    return best

# --- 遊戲開始 ---
suits = ["梅花", "方塊", "愛心", "黑桃"]
deck = [(s, v) for s in suits for v in range(2, 15)]
random.shuffle(deck)

board = [deck.pop() for _ in range(5)]
player_hand = [deck.pop() for _ in range(2)]
com_hand = [deck.pop() for _ in range(2)]

p_best = get_best_hand(player_hand + board)
c_best = get_best_hand(com_hand + board)

print(f"公共牌: {fmt(board)}")
print(f"玩家手牌: {fmt(player_hand)} | 最高牌型: {p_best[2]}")
print(f"電腦手牌: {fmt(com_hand)} | 最高牌型: {c_best[2]}")
print("-" * 40)

if (p_best[0], p_best[1]) > (c_best[0], c_best[1]): print("結果：玩家獲勝！")
elif (p_best[0], p_best[1]) < (c_best[0], c_best[1]): print("結果：電腦獲勝！")
else: print("結果：平手！")