import csv

# 读取 CSV 文件
values = []
with open('501.csv', 'r') as f:
    reader = csv.reader(f)
    next(reader)  # 跳过第一行（文件名）

    # 读取所有数据行
    all_data = list(reader)

    # 取后 1000 步
    last_1000 = all_data[-1000:]

    # 提取第二列的数值
    for row in last_1000:
        values.append(float(row[1]))

# 计算平均值
average = sum(values) / len(values)
min_val = min(values)
max_val = max(values)

print(f'后 1000 步数据平均值：{average:.6f}')
print(f'数据范围：{min_val:.6f} - {max_val:.6f}')
print(f'数据点数：{len(values)}')
