import json
import pandas as pd

# 直接读取本地文件，加载JSON数据
with open("stock_info.json", "r", encoding="utf-8") as f:
    json_data = json.load(f)  # 同样得到带Meta Data的字典

# 提取核心数据：去掉Meta Data，只留时间序列
time_series = json_data["Time Series (Daily)"]  # 结果是：{日期: {带序号的键值对}, ...}
processed_data = []  # 空列表，等待接收处理后的字典

# 遍历：key=日期（如"2025-10-17"），value=该日期的价格数据（带序号的字典）
for date_str, price_dict in time_series.items():
    # 这一步会循环多次，每次处理一个日期的数据
    print(f"正在处理日期：{date_str}")  # 可选：打印进度，确认遍历正常
    # 初始化空字典，存当前日期的“无序号数据”
    clean_price_dict = {}
    clean_price_dict["date"] = date_str  # 新增date字段，值为当前日期（如"2025-10-17"）
    processed_data.append(clean_price_dict)  # 把当前日期的处理结果加入列表
    # 遍历价格数据的每一个键值对（如"1. open": "248.0200"）
    for key_with_num, value in price_dict.items():
        # 去掉序号：用split(". ")分割，取后面的部分（如"1. open"→["1", "open"]→取"open"）
        key_clean = key_with_num.split(". ")[1]  # 核心操作：去掉序号
        clean_price_dict[key_clean] = value  # 存入新字典：{"open": "248.0200", ...}

df = pd.DataFrame(processed_data)

df.to_csv("data.csv", index=False, encoding="utf-8-sig")