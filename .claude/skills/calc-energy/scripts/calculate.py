#!/usr/bin/env python3
"""能耗降低率计算器"""

import math
import re
import sys

# 风阻降低率对应的函数参数：y = a * ln(x) + b
COEFFICIENTS = {
    5:  {"a": 2.21,  "b": -6.73},
    10: {"a": 4.33,  "b": -12.73},
    15: {"a": 6.72,  "b": -19.56},
    20: {"a": 8.28,  "b": -23.19},
    25: {"a": 10.92, "b": -31.16},
    30: {"a": 12.56, "b": -35.35},
    35: {"a": 13.89, "b": -38.20},
}

SUPPORTED_DRAG_REDUCTIONS = list(COEFFICIENTS.keys())
SPEED_RANGE = (20, 100)


def parse_input(user_input: str):
    """解析用户输入，提取风阻降低率和车速"""
    # 提取风阻降低率
    drag_match = re.search(r'(\d+)\s*%', user_input)
    if not drag_match:
        drag_match = re.search(r'(?:风阻 | 风阻降低|drag)[\s:]*(\d+)', user_input, re.IGNORECASE)

    if not drag_match:
        return None, None

    drag_reduction = int(drag_match.group(1))

    # 提取速度
    speed_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:km/h|kmh|公里 | 时速 | 速度|speed)?', user_input)
    if not speed_match:
        speed_match = re.search(r'(?:速度 | 车速|speed)[\s:]*(\d+(?:\.\d+)?)', user_input, re.IGNORECASE)

    if not speed_match:
        return None, None

    speed = float(speed_match.group(1))
    return drag_reduction, speed


def calculate_energy_reduction(drag_reduction: float, speed: float) -> tuple:
    """计算每公里能耗降低率"""
    if drag_reduction not in COEFFICIENTS:
        return None, (
            f"不支持的风阻降低率：{drag_reduction}%\n"
            f"支持的风阻降低率：{SUPPORTED_DRAG_REDUCTIONS}%"
        )

    if not SPEED_RANGE[0] <= speed <= SPEED_RANGE[1]:
        return None, (
            f"车速 {speed} km/h 超出有效范围 {SPEED_RANGE[0]}-{SPEED_RANGE[1]} km/h"
        )

    a, b = COEFFICIENTS[drag_reduction]["a"], COEFFICIENTS[drag_reduction]["b"]
    result = a * math.log(speed) + b

    b_sign = "-" if b < 0 else "+"
    formula = f"y = {a} × ln({speed}) {b_sign} {abs(b)} = {a} × {math.log(speed):.4f} {b_sign} {abs(b)} = {result:.2f}%"

    return result, formula


def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("用法：calculate.py <描述>")
        print("示例：calculate.py '风阻降低 5%，速度 70'")
        sys.exit(1)

    user_input = " ".join(sys.argv[1:])

    drag_reduction, speed = parse_input(user_input)

    if drag_reduction is None:
        print("无法解析输入，请提供风阻降低率和车速")
        print("示例格式：")
        print("  - '风阻降低 5%，速度 70'")
        print("  - '5% 风阻，60km/h'")
        sys.exit(1)

    if speed is None:
        print(f"检测到风阻降低率：{drag_reduction}%，但未找到车速")
        sys.exit(1)

    result, message = calculate_energy_reduction(drag_reduction, speed)

    if result is None:
        print(f"错误：{message}")
        sys.exit(1)

    print(f"风阻降低：{drag_reduction}%")
    print(f"车速：{speed} km/h")
    print(f"公式：{message}")
    print(f"每公里能耗降低率：{result:.2f}%")


if __name__ == "__main__":
    main()
