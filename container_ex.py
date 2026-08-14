# -*- coding: utf-8 -*-
"""
Created on Thu Jun  4 13:23:27 2026

@author: user
"""

# list1 = [60, 70, 80]
# # list1[3] = 90
# list1.append(90)
# print(list1)

# practice 1 - List

pot = ["草蛉蟲", "雙角獸角的粉末", "節肢動物的眼睛", "河童的鱗片"]

pot.pop(3)
pot.insert(0, "催狂魔的眼淚")
pot[2] = "獨角獸的毛"
pot.reverse()

print("大釜最終成分：", pot)

# practice 2 - Dict

shop = {"泡麵":50, "罐頭":80, "純淨水":100}

shop["純淨水"] = 300
shop["霰彈槍子彈"]  =500

if "泡麵" in shop:
    # print("泡麵還有貨，價格是 " +str(shop["泡麵"]) + " 硬幣")
    print(f"泡麵還有貨，價格是 {shop["泡麵"]} 硬幣")
    
    # 買走泡麵
    del shop["泡麵"]
    print("泡麵被買走了")
else:
    print("泡麵沒貨了")

# practice 3 - Set

captain_white_list = ["張三", "李四", "王五", "張三", "趙六"]
infrared_list = ["李四", "王五", "神秘外星人X", "趙六", "李四"]

captain_white_list = set(captain_white_list)
infrared_list = set(infrared_list)

print("隊長的白名單：", captain_white_list)
print("紅外線名單：", infrared_list)

inter_list = captain_white_list.intersection(infrared_list)
diff_list_1 = captain_white_list.difference(infrared_list)
diff_list_2 = infrared_list.difference(captain_white_list)

print("交集名單：", inter_list)
print("差集名單：", diff_list_1, diff_list_2)