import math

# 风阻降低率对应的函数参数：y = a * ln(x) + b
# 其中 x 是车速 (km/h)，y 是每公里能耗降低率 (%)
coefficients = {
    5:  {"a": 2.21,  "b": -6.73},
    10: {"a": 4.33,  "b": -12.73},
    15: {"a": 6.72,  "b": -19.56},
    20: {"a": 8.28,  "b": -23.19},
    25: {"a": 10.92, "b": -31.16},
    30: {"a": 12.56, "b": -35.35},
    35: {"a": 13.89, "b": -38.20},
}

def calculate_energy_reduction(drag_reduction, speed):
    """计算每公里能耗降低率"""
    params = coefficients.get(drag_reduction)
    if params is None:
        raise ValueError(f"不支持的风阻降低率：{drag_reduction}%")
    a, b = params["a"], params["b"]
    return a * math.log(speed) + b

# 速度范围 20-100 km/h
speeds = list(range(20, 101, 5))

print("=" * 95)
print("每公里能耗降低率 (%) 随车速变化表")
print("=" * 95)

# 打印表头
header = f"{'车速':>8}"
for drag in [5, 10, 15, 20, 25, 30, 35]:
    header += f" | 风阻降低 {drag}%".center(12)
print(header)
print("-" * 95)

# 打印每一行数据
for speed in speeds:
    row = f"{speed:>8}"
    for drag in [5, 10, 15, 20, 25, 30, 35]:
        energy_reduction = calculate_energy_reduction(drag, speed)
        row += f" | {energy_reduction:>10.2f}"
    print(row)

print("=" * 95)

# 保存为 CSV 文件
csv_path = "energy_consumption_results.csv"
with open(csv_path, "w", encoding="utf-8") as f:
    # 写入表头
    f.write("车速 (km/h)")
    for drag in [5, 10, 15, 20, 25, 30, 35]:
        f.write(f",风阻降低{drag}%")
    f.write("\n")
    # 写入数据
    for speed in speeds:
        f.write(str(speed))
        for drag in [5, 10, 15, 20, 25, 30, 35]:
            f.write(f",{calculate_energy_reduction(drag, speed):.4f}")
        f.write("\n")

print(f"\n结果已保存到：{csv_path}")
